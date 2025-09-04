import os
import powsys
import controls
import traceback
import plotting as plot

if __name__ == '__main__':

    # Knoten Daten: (min voltage, max voltage)
    nodes = [(1,150),(1,150),(1,150),(1,150)]

    # Kanten Daten: (von Node, zu Node, min power, max power, widerstand/conductance)
    edges = [(0,1,0,50,5.05),(2,1,0,60,5.05),(2,0,0,50,5.05),(2,3,0,50,5.05)]

    # Generatoren Daten: (an Knoten, Mindestbetriebspower, Max Betriebspower, Betriebskosten, Geschwindigkeit, Startwert Leistung)

    gens = [(0, 5, 15, 4, 2, 12),
            (1, 3, 10, 3, 2, 3),
            (2, 6, 20, 10, 5, 15),
            (3, 5, 12, 1, 3, 0)]

    # Load Daten: (an Knoten, Typ der Dateneingabe, Bedarf, delta(bei truncGaus: muh, sigma, linker bound, rechter bound))
    # Load Daten: (an Knoten, Bedarf)
    #loads = [(2,5),(0,10)]
    #loads = [(1,'fix',[15,15,15,15,15,15,15,15,15,15,15],[1,3,2,1,2,3,2,-1,2,-1,2,1])]
    loads = [(1, '2truncGaus', [15,1,12,17], [1,1,-0.1,1]),
             (0, '2truncGaus', [15,1,12,17], [1,1,-0.1,1])]

    #battery: (Knoten, Referenz Spannung, Kapazität)
    bat_node = (0,110,'inf')

    T = 4
    K = 100
    solverTimeLimit = 3

    sys = powsys.PowerSystem(nodes, edges, loads, gens, K, bat_node)
    loads = sys.loads
    gens = sys.gens

    print('Incidence matrix\n', sys.I)
    print('Admittance matrix\n', sys.Y)

    controls.CentralOP.solverTime = solverTimeLimit
    c = controls.Central(horizon=T, totalTime=K)
    c.setSystem(sys)
    sys.setControl(c)

    if not os.path.exists('Sys problem formulation data'):
        os.mkdir('Sys problem formulation data')
    if not os.path.exists('MPC problem formulation data'):
        os.mkdir('MPC problem formulation data')
    if not os.path.exists('Plots from generated data'):
        os.mkdir('Plots from generated data')

    try:
        for k in range(K):
            print('\nIteration {}: '.format(k))
            c.run(k)
            sys.getFeedback(k)
            print('\nIteration {} done.\n'.format(k))
    except Exception as e:
        print('\nCaught Error during run method: \n\n {}'.format(traceback.format_exc()))
        pass

    plot.PowerTrajectories(gens, loads, sys, K)

    plot.LossSysPlot(gens, loads, sys, K)
