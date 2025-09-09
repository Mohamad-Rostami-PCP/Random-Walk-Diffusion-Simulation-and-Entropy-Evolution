import numpy as np
from random import random
import math
import matplotlib.pyplot as plt
import time

# General Variables


N = 10000  # Number of Steps
M = 600  # Number of Molecules
R = np.zeros((2, M))  # Our_final Molecules Coordinates
Time_track = 10000
I = 30  # Cell Numbers in a axis


# Generating Random Walks

def RandomWalker(N_steps):
    Position_t = np.zeros((Time_track, 2))
    step = N_steps/Time_track
    counter = 0
    x = 0
    y = 0
    for j in range(N_steps):

        if (j % step) == 0:

            Position_t[counter][0] = x
            Position_t[counter][1] = y
            counter = counter + 1

        delta_x = (random() * 2) - 1
        delta_y = (random() * 2) - 1

        x += delta_x
        y += delta_y

    return Position_t


# Collector
def Collector(M):
    Location_t_a_e = np.zeros((Time_track, 2, M))
    for i in range(M):  # iteration on elements
        Location_t_a_i = RandomWalker(N)  # final location of a molecule
        x = Location_t_a_i[Time_track - 1][0]
        y = Location_t_a_i[Time_track - 1][1]
        R[0][i] = x
        R[1][i] = y
        Location_t_a_e[:, :, i] = Location_t_a_i
    return Location_t_a_e


# Mug picture Grapher
def Picture_Grapher(Coord):
    X_coord = Coord[0]
    Y_coord = Coord[1]

    plt.figure()
    plt.plot(X_coord, Y_coord, 'o', ms=8)
    plt.title("Cream Distribution Picture")


# GridMaker
def GridMaker(CoordSet):
    X = CoordSet[0]
    Y = CoordSet[1]

    Cells = np.zeros((I, I))

    Length_X = (np.max(X) - np.min(X)) / I
    Length_Y = (np.max(Y) - np.min(Y)) / I

    for i in range(M):  # Iterate on elements
        x_cor = X[i]
        y_cor = Y[i]

        for j in range(I):  # Iterate on their X cells
            x_start = j * Length_X
            x_end = (j + 1) * Length_X

            if x_start <= x_cor < x_end:
                for k in range(I):  # Iterate on their Y cells
                    y_start = j * Length_Y
                    y_end = (j + 1) * Length_Y

                    if y_start <= y_cor < y_end:
                        Cells[j][k] += 1

    return Cells


# Entropy Calculator

def EntropyCalc(CellDistrib):
    CellDistrib /= M

    Entropy = 0

    for p_i in CellDistrib.flat:
        if p_i != 0:
            Entropy += (-1) * p_i * np.log(p_i)


    return Entropy


# Entropy Arranger

def EntropyArrange(R_t_a_e):
    Entropy = np.arange(Time_track)
    for i in range(Time_track):
        Grid = GridMaker(R_t_a_e[i, :, :])
        Entropy[i] = EntropyCalc(Grid)
    return Entropy


def EntropyPlotter(E_t):
    plt.figure()
    plt.plot(E_t)
    plt.title("Entropy evolution")
    plt.ylabel('Entropy')
    plt.xlabel('time (s)')


# ------------------------------ Run Section


Location_t_a_e = Collector(M)
Picture_Grapher(R)

E_t = EntropyArrange(Location_t_a_e)
EntropyPlotter(E_t)


plt.show()
