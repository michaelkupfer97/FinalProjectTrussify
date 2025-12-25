# -*- coding: utf-8 -*-
"""
Created on Fri Mar 28 14:51:11 2025

@author: Zohar
"""
import pandas as pd
import random
import math
import os
import matplotlib.pyplot as plt
import time

start_time = time.time()


# פונקציה לחישוב זווית בין שני נקודות
def polar_angle_deg(x1, y1, x2, y2):
    angle = math.degrees(math.atan2(y2 - y1, x2 - x1))
    if angle < 0:
        angle += 360
    return angle


# קריאת נתונים מקובץ
df = pd.read_csv("data4.csv")

# יצירת תיקייה לשמירת הגרפים
output_dir = "graphs1"
os.makedirs(output_dir, exist_ok=True)

beams_data = []  # נתונים עבור כל beam
connections_data = []  # נתונים עבור כל חיבור

# יצירת גרפים עבור 5 beams ראשונים
for beam_index, beam_id in enumerate(df["ID"].unique()[:9999], start=1):
   # plt.figure(figsize=(6, 6)) גם בהערה לשים לב

    # שליפת הנתונים עבור הקורה
    row = df[df["ID"] == beam_id].iloc[0]
    wx, hy, px, py = row["Wx"], row["Hy"], row["Px"], row["Py"]

    # הגדרת נקודות התמיכה והעומס
    support_left = (0, 0)  # תמיכה שמאלית
    load_point = (px, py)  # נקודת עומס
    support_right = (wx, 0)  # תמיכה ימנית

    # הוספת נקודות דמוי D ו-F אם נדרש
    angle_A_C = math.degrees(math.atan2(hy, px))  # זווית A→C
    angle_B_C = polar_angle_deg(wx, 0, px, hy)  # זווית B→C

    # אם הזווית A→C < 33°, הוסף את הצלעות D ו-F
    if angle_A_C < 33:
        x_D = px - hy  # חישוב x_D עבור צלע D
        if x_D < 0:
            x_D = 0  # אם ה-x-D יצא קטן מדי, הגדר אותו כ-0
        x_F = x_D
        connections = [("A", "D"), ("A", "F"), ("F", "D"), ("F", "C"), ("F", "B"), ("C", "D"), ("C", "B")]
    # אם הזווית B→C > 147°, הוסף את הצלעות D ו-F
    elif angle_B_C > 147:
        x_D = px + hy  # חישוב x_D עבור צלע D
        x_F = x_D
        connections = [("A", "C"), ("A", "F"), ("F", "D"), ("F", "C"), ("F", "B"), ("C", "D"), ("D", "B")]
    else:
        x_D = px
        x_F = px
        connections = [("A", "C"), ("A", "F"), ("F", "C"), ("F", "B"), ("C", "D"), ("D", "B")]

    nodes = {
        "A": (0, 0),
        "B": (wx, 0),
        "C": (px, hy),
        "D": (x_D, hy),
        "F": (x_F, 0)
    }

    # הוספת הצלעות והחישובים לנתונים
    connection_list = []  # עבור הצגת הגרף
    for (start, end) in connections:
        x1, y1 = nodes[start]
        x2, y2 = nodes[end]
        angle = polar_angle_deg(x1, y1, x2, y2)
        connection_list.append((start, end, angle))
        connections_data.append({
            "beam_id": beam_id,
            "connection": f"{start}-{end}",
            "start_x": x1,
            "start_y": y1,
            "end_x": x2,
            "end_y": y2,
            "angle_deg": round(angle, 1)
        })
"""""""""
    # ציור הגרף
    for (start, end, angle) in connection_list:
        x1, y1 = nodes[start]
        x2, y2 = nodes[end]
        plt.plot([x1, x2], [y1, y2], 'bo-', lw=2)
        mid_x = (x1 + x2) / 2
        mid_y = (y1 + y2) / 2
        plt.text(mid_x, mid_y, f"{round(angle, 1)}°", color='red', fontsize=10, bbox=dict(facecolor='white', alpha=0.6, edgecolor='none'))

    for label, (x, y) in nodes.items():
        plt.plot(x, y, 'ks', markersize=8)
        plt.text(x, y, f" {label}", fontsize=12, color='purple')

    plt.title(f"Beam {beam_id}")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.axis('equal')
    plt.grid(True)

    # שמירת הגרף
    plot_filename = os.path.join(output_dir, f"beam_{beam_index}.png")
    plt.savefig(plot_filename)
    plt.close()
"""
# שמירת נתוני ה-beam
beams_data.append({
    "beam_id": beam_id,
    "width": wx,
    "height": hy,
    "load_x": px,
    "load_val": py,
    "A": nodes["A"],
    "B": nodes["B"],
    "C": nodes["C"],
    "D": nodes["D"],
    "F": nodes["F"],
    "x_D": x_D
})

# שמירת הנתונים לקובץ CSV
beams_df = pd.DataFrame(beams_data)
beams_df.to_csv("beams_with_conditions1.csv", index=False)

connections_df = pd.DataFrame(connections_data)
connections_df.to_csv("connections_with_conditions1.csv", index=False)

end_time = time.time()

elapsed_time = end_time - start_time

print(f"הזמן שלקח לבלוק הקוד לרוץ: {elapsed_time:.2f} שניות")

print("✅ קובץ 'beams_with_conditions.csv' נוצר בהצלחה!")
print("✅ קובץ 'connections_with_conditions.csv' נוצר בהצלחה!")
print("✅ 5 גרפים נשמרו בתיקיית 'graphs4'.")
