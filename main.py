import pandas as pd
import numpy as np

import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D


def load_data(path):

    def get_column_data(data, name):
        column = data[name].values
        n = int(len(column))

        rdata = np.zeros((n))
        for i in range(n):
            rdata[i] = float(column[i])

        return rdata

    data = pd.read_excel(path)
    print(data)

    rows = int(data.shape[0])
    cols = int(data.shape[1]) - 2
    matrix = np.zeros((rows, cols))
    titles = data.columns

    for i in range(cols):
        column = get_column_data(data, titles[i + 1])
        for j in range(len(column)):
            matrix[j, i] = column[j]

    return matrix, titles[1:-1]


def get_row(data, r):
    ncols = np.shape(data)[1]
    row = np.zeros(ncols)

    for j in range(ncols):
        row[j] =  data[r, j]

    return row


def voronin(path, gs, doMax):
    data, options = load_data(path)
    ncols = np.shape(data)[1]
    scores = np.zeros(ncols)

    ncrit = len(gs)
    nrows = ncrit





    rows = [None] * ncrit
    for i in range(ncrit):
        rows[i] = get_row(data, i)
        rows[i] += 0.01 # NOTE: to prevent divisions by zero




    x = np.arange(ncols)
    y = np.arange(nrows)
    x, y = np.meshgrid(x, y)

    x = x.ravel()
    y = y.ravel()

    z = [None] * (nrows * ncols)
    col = [None] * (nrows * ncols)
    for cri in range(ncrit):
        for opt in range(ncols):
            z[opt + ncols * cri] = gs[cri] * rows[cri][opt] / np.sum(rows[cri])
            col[opt + ncols * cri] = "green" if doMax[cri] else "red"

    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')

    ax.bar3d(x, y, np.zeros_like(z), 0.8, 0.8, z, color=col, shade = True)

    ax.set_title("Visualized")
    ax.set_xlabel("Things")
    ax.set_ylabel("Criteria")
    ax.set_zlabel("Score")

    plt.show()





    for i in range(ncrit):
        if doMax[i]:
            rows[i] = 1.0 / rows[i]

    for i in range(ncrit):
        rows[i] = rows[i] / np.sum(rows[i])









    gsum = sum(gs)
    for i in range(ncrit):
        gs[i] = gs[i] / gsum


    for i in range(ncols):
        scores[i] = 0
        for c in range(ncrit):
            scores[i] += gs[c] * (1 - rows[c][i]) ** (-1)


    indexes = np.argsort(scores)

    print(indexes)
    for j in range(len(indexes)):
        i = indexes[j]
        print(options[i], scores[i])


    return


def main():
    gs = [     5,     1,     4,     1,     1,     2,     2, ]
    ms = [  True,  True, False, False, False,  True,  True, ]
    voronin("data.xls", gs, ms)





main()

