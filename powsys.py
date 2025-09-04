import numpy as np
import scipy.stats as stats
from gurobipy import GRB
import controls

class PowerSystem:

    def __init__(self, nodes, edges, loads, gens, K, bat_node = (0,1,'inf')):
        '''Battery specs'''
        self.K = K
        self.batNode = bat_node[0]
        self.voltRef = bat_node[1]
        self.batCapacity = bat_node[2]

        '''Structure and data of graph'''
        self.n = len(nodes)
        self.nodes = {i:Node(data) for i,data in enumerate(nodes)}
        # Battery node has the predefined reference voltage:
        self.nodesExceptRefNode = {i: node for i, node in self.nodes.items() if not self.batNode == i}
        # Vector with zeros only the node with battery has 1
        self.nodes01RefNodeVec = [1 if self.batNode == i else 0 for i in self.nodes.keys()]

        self.edges = ({e.get_index():e for e in [Edge(data) for data in edges]})
        self.createAdmittance()

        self.loads = Loads(loads_data=loads, nodes = self.nodes, K = self.K)
        self.gens = Generators(gens_data=gens, nodes = self.nodes, K = self.K)

        '''Power and Voltage solutions'''
        self.mpcVoltTraj = {}
        self.realVoltTraj = {} # {i:[] for i in range(self.n)}
        self.realFlowTraj = {}

        self.batTraj = [0]

        self.K = K


    def createAdmittance(self):
        ''' ZL ist eine Diagonalmatrix mit invertierten Widerständen der Leitungen auf der Diagonale
        und I ist die Incidence matrix der Kanten'''
        self.ZL = np.zeros((len(self.edges),len(self.edges)))
        self.I = np.zeros((len(self.nodes),len(self.edges)))

        for edge_number,edge in enumerate(self.edges.values()):
            self.I[edge.von][edge_number]=-1
            self.I[edge.zu][edge_number]=1
            self.ZL[edge_number][edge_number] = 1/edge.resistance # conductance = 1/resistance
        self.Y = self.I @ self.ZL @ np.transpose(self.I)

    def getVMinMax(self):
        mins = np.array([node.v_min for node in self.nodes.values()])
        maxs = np.array([node.v_max for node in self.nodes.values()])
        return ( mins, maxs)

    def setTrajectory(self,sol_dict,k):
        self.mpcVoltTraj.update({k:sol_dict['v'][0]})

    def getFeedback(self, k):

        '''Create the PF Problem, get and save all solutions and print some information in terminal'''

        '''Create the PF Problem'''
        opHandler = controls.CentralOP(1,self,self.gens,self.loads,k,typ='System PF Optimization Problem')
        opHandler.addPFExtras(self.batCapacity, k)

        print('Sys PF problem has the values:')

        opHandler.optimize()

        '''Get and save all the solutions'''
        solSys = opHandler.getSolution()

        voltage = solSys['v'][0]
        voltage.update({self.batNode: self.voltRef})
        self.realVoltTraj.update({ k: voltage })

        flows = solSys['s'][0]
        self.realFlowTraj.update({k:flows})

        self.batTraj.append( solSys['bat'] )  # + self.batTraj[-1] Wir wollen die Leistung, das würde aber die Leistungen aufsummerien, also die verbrauchte Energie in der Batterie abspeichern.

        '''Print some information in the terminal'''
        [print('Line ({},{}) has power flow {}'.format(i,j, self.realFlowTraj[k][i,j])) for (i,j) in self.edges]
        [print('Node {} has {} Volt'.format(node, self.realVoltTraj[k][node])) for node in range(self.n)]
        print('The batterie has changed from {} to {}.'.format(self.batTraj[-2],self.batTraj[-1]))


    def setControl(self, control):
        self.control = control


class Node():
    def __init__(self, data):
        self.v_min = data[0]
        self.v_max = data[1]

class Edge():
    def __init__(self, data):
        self.von = data[0]
        self.zu = data[1]
        self.opposite = (self.zu,self.von)
        self.hasData = False
        if len(data)>2:
            self.p_min = data[2]
            self.p_max = data[3]
            self.resistance = data[4]
            self.hasData = True

    def get_index(self):
        return (self.von, self.zu)

class Participants(dict):

    def __init__(self, parties_data, nodes, K, partytyp):

        '''Depending on the type of Participants (Load or Generator) it creates dictionaries of them'''
        genClass = Generator
        loadClass = Load

        Participant = {'Load': loadClass, 'Generator': genClass}

        self.amount = len(parties_data)

        '''artificially create generators / loads in every node, although there are none to avoid key errors'''
        self.update({index: Participant[partytyp](index,K) for index, node in nodes.items()})

        '''find the generator / load by the index and set the data'''
        [self[party_data[0]].setData(number,party_data) for number,party_data in enumerate(parties_data)]

    def getTrajectory(self, typen, K):

        '''Depending on the requested power trajectory typs in typen it returns lists of these trajectories for each participant with data'''
        trajectories = {}

        for typ in typen:
            trajOfTyp = {}
            for i in self.keys():
                if self[i].hasData:
                    try:
                        trajOfGenerator = self[i].Traj[typ][:K]
                    except:
                        print('Data was missing for Generator in Node '+ str(i))
                    trajOfTyp.update({i:trajOfGenerator})
            trajectories.update({typ:trajOfTyp})

        if len(typen)==1:
            trajectories = trajOfTyp
        return trajectories

class Generators(Participants):

    def __init__(self, gens_data, nodes, K):
        super().__init__(gens_data, nodes, K, 'Generator')

    def getCosts(self):
        return np.array([gen.cost if gen.hasData == True else 0 for gen in self.values()])

    def getMPCVariables(self, op,k):
        p, p_icg, z = np.zeros(len(self),dtype=object), np.zeros(len(self),dtype=object), np.zeros(len(self),dtype=object)
        for i, gen in self.items():
            if gen.hasData == True:
                p[i] = op.addVar(lb=gen.p_min, ub=gen.p_max, name="p_{}_{}".format(k,i))
                p_icg[i] = op.addVar(lb=gen.p_min, ub=gen.p_max, name="p_icg_{}_{}".format(k,i))
                z[i] = op.addVar(vtype=GRB.INTEGER, lb=0, ub=1, name="z_{}_{}".format(k,i))
            else:
                p[i] = 0
                p_icg[i] = 0
                z[i] = 0
        return p, p_icg, z

    def setTrajectory(self,sol_dict):

        '''Takes the results of the MPC calculation and appends only the first control response k=0 to the trajectory'''
        k = 0
        for node_i, gen in self.items():
            if gen.hasData:
                p_icg = sol_dict['p_icg'][k][node_i]
                z = sol_dict['z'][k][node_i]
                p = sol_dict['p'][k][node_i]
                gen.addPTrajectory(p_icg,z,p)

    def getOperation(self,typ,i,k):
        if self[i].hasData:
            return self[i].Traj[typ][k]
        else:
            return 0

class Loads(Participants):

    def __init__(self, loads_data, nodes, K):

        super().__init__(loads_data, nodes, K, 'Load')

    def getEstimation(self,k,i):
        result = self[i].pow[k]
        return result

    def getTrueLoad(self, k, i):
        return self[i].delta[k] + self[i].pow[k]

class Participant():
    def __init__(self, node):
        self.node = node
        self.hasData = False

    def setpartData(self, inputNumber):
        '''number, um nachzuvollziehen, der wievielte Eintrag es ist'''
        self.number = inputNumber + 1
        self.hasData = True

class Generator(Participant):

    def __init__(self, index,K):
        super().__init__(index)

    def setData(self, inputNumber,data):
        self.p_min = -10
        self.p_mind = data[1]
        self.p_max = data[2]
        self.cost = data[3]
        self.p_delta = data[4]

        '''set initial trajectory'''
        self.Traj = {'p_icg':[],'z':[],'p':[]}
        p_icg_0 = data[5]
        z_0 = data[5]>=self.p_mind
        p_0 = z_0 * p_icg_0
        self.addPTrajectory( p_icg_0, z_0, p_0)
        super().setpartData(inputNumber)

    def __str__(self):
        return str("Gen at Node {} - Min: {}, Mind.Betrieb: {}, Max: {}".format(self.node,self.p_min,self.p_mind,self.p_max))

    def getVariables(self):
        return False

    def addPTrajectory(self,p_icg, z, p):
        self.Traj['p_icg'].append(p_icg)
        self.Traj['z'].append(z)
        self.Traj['p'].append(p)


class Load(Participant):

    def __init__(self, index,K):
        super().__init__(index)
        self.K = K
        self.pow = [0]*(K+1)
        self.delta = [0]*(K+1)

    def setData(self, inputNumber, data):
        super().setpartData(inputNumber)

        if data[1]=='fix':
            self.pow = data[2]
            self.delta = data[3]

        elif data[1]=='gaus':

            '''Not implemented yet!'''
            self.pow = [0]*self.K
            self.data = [0]*self.K

        elif data[1]=='truncGaus':
            fixValue = data[2]
            self.pow = [fixValue] * (self.K + 1)

            muh = data[3][0]
            sigma = data[3][1]
            lower = data[3][2]
            upper = data[3][3]
            trunc_norm = stats.truncnorm((lower - muh) / sigma, (upper - muh) / sigma, loc=muh, scale=sigma)
            self.delta = trunc_norm.rvs(self.K+1)

            real_p = [p+d for p, d in zip(self.pow,self.delta)]

        elif data[1]=='2truncGaus':

            muh = data[2][0]
            sigma = data[2][1]
            lower = data[2][2]
            upper = data[2][3]
            trunc_norm = stats.truncnorm((lower - muh) / sigma, (upper - muh) / sigma, loc=muh, scale=sigma)
            self.pow = trunc_norm.rvs(self.K+1)

            muh = data[3][0]
            sigma = data[3][1]
            lower = data[3][2]
            upper = data[3][3]
            trunc_norm = stats.truncnorm((lower - muh) / sigma, (upper - muh) / sigma, loc=muh, scale=sigma)
            self.delta = trunc_norm.rvs(self.K+1)

            real_p = [p+d for p, d in zip(self.pow,self.delta)]

        self.Traj = {'p':self.pow,'p_delta':self.delta,'p_real':real_p}


