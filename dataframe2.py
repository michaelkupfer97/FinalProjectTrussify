# -*- coding: utf-8 -*-
"""
Created on Fri Mar 28 12:07:33 2025

@author: Zohar
"""

import pandas as pd
import random

# import matplotlib.pyplot as plt

df = pd.DataFrame(columns=["ID", "Wx", "Wy", "Hx", "Hy", "Px", "Py"])
for i in range(1, 10000):
    height = round(random.uniform(1, 6), 2)
    width = round(random.uniform(2 * height, 3 * height), 2)

    # בחירת שליש (1 או 3) בצורה רנדומלית
    third = random.choice([1, 3])

    if third == 1:
        px = round(random.uniform(0, width / 3), 2)  # שליש ראשון
    else:
        px = round(random.uniform(3 * width / 3, width), 2)  # שליש שלישי

    df.loc[i] = [i, width, 0, 0, height, px, height]

df.to_csv("data2.csv", index=False, encoding="utf-8")