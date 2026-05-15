import pandas as pd
import numpy as np
import math

import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D


COL_SHOP_INDEX          = "Код магазину"
COL_SHOP_INDEX_LOOPUP   = "Код магазину 2"
COL_DATE                = "Дата"
COL_COUNT               = "КільКість реалізацій"
COL_BUY_PRICE           = "Собівартість одиниці"
COL_SELL_PRICE          = "Ціна реализації"
COL_REGION              = "Регіон"

REGION_EAST = "Схід"
REGION_DS = "Днепро-Слобідський"
REGION_WEST = "Західний"
REGION_MID = "Центральний"
REGION_SOUTH = "Південний"

REGIONS = [ REGION_EAST, REGION_DS, REGION_WEST, REGION_MID, REGION_SOUTH ]



def sample_least_squares(x, C):
    p = np.zeros(len(C))
    for i in range(len(C)):
        p[i] = math.pow(x, i)
    r = np.dot(p, C)
    return r

def least_squares(data, p, increment = 0):
    p += 1
    n = len(data)
    Y = np.zeros((n, 1))
    F = np.zeros((n, p))
    FR = np.zeros((n + increment, p))
    for i in range(n):
        Y[i, 0] = float(data[i])
        for pp in range(p):
            F[i, pp] = math.pow(float(i), pp)
        # F[i, p - 1] = math.exp(-0.02 * (i - 300))

    for i in range(n + increment):
        for pp in range(p):
            FR[i, pp] = math.pow(float(i), pp)
        # FR[i, p - 1] = math.exp(-0.02 * (i - 300))

    FT = F.T
    C = np.linalg.inv(FT.dot(F)).dot(FT).dot(Y)

    result = FR.dot(C)
    C = C[:, 0]
    return result, C



def main():
    data_sales = pd.read_excel("./Lab_work_7/Pr_1.xls", usecols = [ COL_SHOP_INDEX, COL_DATE, COL_COUNT, COL_BUY_PRICE, COL_SELL_PRICE ])
    data_shops = pd.read_excel("./Lab_work_7/Pr_1.xls", usecols = [ COL_SHOP_INDEX_LOOPUP, COL_REGION ])

    data = data_sales.merge(data_shops, left_on = COL_SHOP_INDEX, right_on = COL_SHOP_INDEX_LOOPUP)


    for region in REGIONS:
        data_reg = data[data[COL_REGION] == region]
        data_reg.groupby(COL_DATE)[COL_COUNT].sum()

        data_summed = data_reg.groupby(COL_DATE, as_index=False)[COL_COUNT].sum()
        data_summed = data_summed.sort_values(COL_DATE).reset_index(drop=True)

        arr_date  = data_summed[COL_DATE].to_numpy()
        arr_count = data_summed[COL_COUNT].to_numpy()

        arr_ls, _ = least_squares(arr_count, 10)




        plt.plot(arr_date, arr_count)


        plt.plot(arr_date, arr_ls)

        plt.xlabel("Дата")
        plt.ylabel("Продажі")
        plt.title(region)
        plt.show()

main()

