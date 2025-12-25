# -*- coding: utf-8 -*-
"""
Created on Sun Mar 16 17:17:40 2025

@author: MZI 
"""
import pandas as pd
import random
import matplotlib.pyplot as plt

df = pd.DataFrame(columns=["ID", "Wx", "Wy", "Hx", "Hy", "Px", "Py"])
for i in range(1, 10000):
    height = round(random.uniform(1, 6), 2)
    width = round(random.uniform(1, 3 * height), 2)
    px = round(random.uniform(width / 3, (width * 2) / 3), 2)

    df.loc[i] = [i, width, 0, 0, height, px, height]

df.to_csv("data.csv", index=False, encoding="utf-8")
