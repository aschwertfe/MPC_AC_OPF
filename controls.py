import gurobipy as gp
from gurobipy import GRB
import numpy as np

class Central():

    def __init__(self, horizon, totalTime):

        self.T = horizon
        self.K = totalTime
        self.ops = []

    def setSystem(self, powSys):
        self.sys = powSys
        self.gens = powSys.gens
        self.loads = powSys.loads

    def run(self, k = 0):

        opHandler = CentralOP(self.T,self.sys, self.gens, self.loads, k, typ='MPC OPF Problem')
        opHandler.addMPCExtras()

        print('MPC problem has the values:')
        opHandler.optimize()
        self.ops.append(opHandler)

        solMPC, solSys = opHandler.getSolution()
        if len(solMPC) > 0:
            {print('{}: {}'.format(key, item)) for key, item in solMPC.items()}
            self.gens.setTrajectory(solMPC)
            self.sys.setTrajectory(solSys,k)


class CentralOP():

    solverTime = 0

    def __init__(self, T, sys, gens, loads, k, typ):

        self.op  = gp.Model()
        self.op.Params.LogToConsole = 0  # keine Ausgaben
        self.infeasible = False
        self.typ = typ
        self.T = T
        self.nodesExceptRefNode = sys.nodesExceptRefNode.keys()
        self.nodes01RefNodeVec = sys.nodes01RefNodeVec
        self.sys = sys
        self.gens = gens
        self.loads = loads
        self.k = k

        '''decision variables'''
        self.mins, self.maxs = sys.getVMinMax() # get voltage bounds
        self.v = np.zeros(shape=(T,sys.n),dtype=object)
        for k in range(T):
            self.createVoltages(k)

        '''line power flows'''
        self.S = np.zeros(shape=(T,sys.n,sys.n),dtype=object)
        for k in range(T):
            self.createLinePowerFlow(k)

    def addMPCExtras(self):

        p, p_icg, z = np.zeros(self.T, dtype=object), np.zeros(self.T, dtype=object), np.zeros(self.T, dtype=object)
        for k in range(self.T):
            p[k], p_icg[k], z[k] = self.gens.getMPCVariables(self.op, k)

        '''power flow'''
        for k in range(self.T):
            for i in range(self.sys.n):
                bat = self.nodes01RefNodeVec[i] * self.sys.batTraj[-1] * (k==0)
                constraint = p[k][i] - bat - self.loads.getEstimation(k=k,i=i) == sum(self.S[k][i][j] for j in range(self.sys.n) )
                self.op.addConstr(constraint, name='powerFlowNode{}'.format(i))

        '''power plant dynamics'''
        for i in range(self.sys.n):
            if self.gens[i].hasData:
                for k in range(self.T):
                    constraint = (1-z[k][i])*self.gens[i].p_mind + z[k][i]*self.gens[i].p_max >= p_icg[k][i]
                    self.op.addConstr( constraint , name='powerPlant')
                    self.op.addConstr( p[k][i] == z[k][i] * p_icg[k][i], name='powerPlant' )
                    self.op.addConstr( p_icg[k][i] >= z[k][i] * self.gens[i].p_mind, name='powerPlant')
                    if k>0:
                        self.op.addConstr( p_icg[k][i] - p_icg[k-1][i] <= self.gens[i].p_delta, name='powerPlant' )
                        self.op.addConstr( -self.gens[i].p_delta <= p_icg[k][i] - p_icg[k-1][i], name='powerPlant' )
                    else:
                        self.op.addConstr( p_icg[k][i] - self.gens.getOperation(typ='p',i=i,k=-1) <= self.gens[i].p_delta, name='powerPlant' )
                        self.op.addConstr( -self.gens[i].p_delta <= p_icg[k][i] - self.gens.getOperation(typ='p',i=i,k=-1), name='powerPlant' )

        obj_func = self.gens.getCosts() @ p_icg.sum(axis=0)
        self.op.setObjective(obj_func, GRB.MINIMIZE)

        self.p, self.p_icg, self.z = p, p_icg, z

        self.op.write("MPC problem formulation data/MPC iteration {}.lp".format(self.k))

    def createLinePowerFlow(self,k):
        for (i, j), edge in self.sys.edges.items():
            self.S[k][i][j] = self.op.addVar(lb=-edge.p_max, ub=edge.p_max,name="S_k{}_i{}_j{}".format(k, i, j))
            self.S[k][j][i] = self.op.addVar(lb=-edge.p_max, ub=edge.p_max,name="S_k{}_i{}_j{}".format(k, j, i))
            constraint = self.S[k][i][j] == self.sys.Y[i, j] * (self.v[k][i] * self.v[k][i] - self.v[k][i] * self.v[k][j])
            self.op.addConstr(constraint, name='powerInLine(k{},i{},j{})'.format(k, i, j))
            constraint = self.S[k][j][i] == self.sys.Y[j, i] * (self.v[k][j] * self.v[k][j] - self.v[k][j] * self.v[k][i])
            self.op.addConstr(constraint, name='powerInLine(k{},i{},j{})'.format(k, j, i))

    def createVoltages(self,k):
        for i in self.nodesExceptRefNode:
            self.v[k][i] = self.op.addVar(lb=self.mins[i], ub=self.maxs[i],name="v_k{}_i{}".format(k, i))
        self.v[k][self.sys.batNode] = self.sys.voltRef

    def addPFExtras(self, batCapacity,k):

        if batCapacity == 'inf':
            self.battery = self.op.addVar(lb=-GRB.INFINITY, name="battery")
        else:
            lower = batCapacity-self.sys.batTraj[-1]
            upper = +batCapacity-self.sys.batTraj[-1]
            print('Battery Capacity in Iteration {} is: Min={}, Max={}]'.format(k,lower,upper))
            self.battery = self.op.addVar(lb=lower, ub=upper, name="battery")

        '''quadrat power flow in grid as objective function:'''
        obj_func = 0
        for i in range(self.sys.n):
            obj_i = self.nodes01RefNodeVec[i] * self.battery + self.gens.getOperation('p', i,k) - self.loads.getTrueLoad(k,i) - sum(
                self.S[0][i][j] for j in range(self.sys.n))
            obj_func += obj_i ** 2
        self.op.setObjective(obj_func, GRB.MINIMIZE)

        self.op.write("Sys problem formulation data/Sys PF iteration {}.lp".format(k))

    def optimize(self):

        self.op.params.NonConvex = 2  # quadratische Gleichheitsbedingung handlen
        self.op.setParam('TimeLimit', type(self).solverTime)

        self.op.optimize()
        if self.op.status == GRB.INFEASIBLE:
            print('Infeasible')
            self.infeasible = True
        else:
            print('The',self.typ, 'has the objective Value:' , self.op.objVal)

    def getSolution(self):
        solutionMPC, solutionSys = {}, {}
        try:
            v = {k: {i: v_k[i].X for i in self.nodesExceptRefNode} for k, v_k in enumerate(self.v)}
            s = {k: {(i, j): S_k[i][j].X for (i, j) in self.sys.edges} for k, S_k in enumerate(self.S)}

            if self.typ == 'MPC OPF Problem':
                p = {k: {i: p_ki.X for i, p_ki in enumerate(p_k) if self.gens[i].hasData} for k, p_k in enumerate(self.p)}
                p_icg = {k: {i: p_icg_ki.X for i, p_icg_ki in enumerate(p_icg_k) if self.gens[i].hasData} for k, p_icg_k in enumerate(self.p_icg)}
                z = {k: {i: z_ki.X for i, z_ki in enumerate(z_k) if self.gens[i].hasData} for k, z_k in enumerate(self.z)}
                solutionMPC = {'p': p, 'z': z, 'p_icg': p_icg}
                solutionSys = {'v': v, 's': s}

            elif self.typ=='System PF Optimization Problem':
                solutionSys = {'v': v, 's': s,'bat':self.battery.X}

        except:
            if self.infeasible:
                print('\nTHE OPF PROBLEM HAS AN INFEASIBLE SET - Data could not be retrieved\n')
        if self.typ == 'MPC OPF Problem':
            return solutionMPC, solutionSys
        elif self.typ =='System PF Optimization Problem':
            return solutionSys


class Distributed():

    def __init__(self):
        print('Distributed')