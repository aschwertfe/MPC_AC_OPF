import matplotlib.pyplot as plt
import traceback
import numpy as np

def PowerTrajectories(gens, loads, sys,K):
    try:
        bat_trajectory = sys.batTraj

        p_trajectory = gens.getTrajectory(['p_icg'], K)
        K_fehlerfrei = len(p_trajectory[0]) # K_fehlerfrei is the number of iterations which could be generated until an error occurred (due to an infeasible set)
        for i, p_icg in p_trajectory.items():
            plt.step(range(K_fehlerfrei), p_icg, label='Plant in node '+str(i))
            #plt.plot(k, p_in, 'o--', color='grey', alpha=0.3)

        plt.step(range(K_fehlerfrei), bat_trajectory[:len(p_trajectory[0])], label='Battery in node ' + str(sys.batNode))

        K_fehlerfrei = min(K, K_fehlerfrei+1) # one would probably like to know what the values of the loads were before the system crashed due to an infeasible set
        p_trajectory = loads.getTrajectory(['p_real'],K_fehlerfrei)

        for i, p in p_trajectory.items():
            plt.step(range(K_fehlerfrei), p, label='Load in node ' + str(i))


        plt.legend(title='Power')
        plt.title('Power trajectories')
        plt.savefig('Plots from generated data/PowerTrajectories')
        plt.show()

    except Exception as e:
        print('\nPresumably the error is due to missing data, but read the following error:\n\n {}'.format(traceback.format_exc()))
        pass



def LossSysPlot(gens, loads, sys, K):

    try:
        generatorPower = gens.getTrajectory(['p'],K)
        genPowTime = np.sum( np.array(list(generatorPower.values())) ,axis=0)

        loadPower = loads.getTrajectory(['p_real'],K)
        loadPowTime = np.sum(np.array(list(loadPower.values())), axis=0)

        K_fehlerfrei = len(generatorPower[0])
        loadPowTime = loadPowTime[:K_fehlerfrei]
        genPowTime = genPowTime[:K_fehlerfrei]
        batTraj = [0]+sys.batTraj[:K_fehlerfrei-1]

        plt.step(range(K_fehlerfrei), genPowTime - loadPowTime - batTraj, label='Transmission line loss')
        #plt.step(range(K_fehlerfrei), batTraj, label='Battery')

        plt.legend(title='power')
        plt.title('Battery and loss')
        plt.savefig('Plots from generated data/SysLineLosses')
        plt.show()

    except Exception as e:
        print('\nPresumably the error is due to missing data, but read the following error:\n\n {}'.format(traceback.format_exc()))
        pass