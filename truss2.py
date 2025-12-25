# -*- coding: utf-8 -*-
"""
Created on [תאריך]
@author: Zohar
TRUSS2 – מבנה עם 3 קודקודים בסיסיים (A, B, C) ו-4 קודקודים נוספים (D, E, F, G)
מבנה שונה בהתאם למיקום נקודת העומס:
• במקרה של "שליש שלישי" (Px >= 2/3 מ-Wx): מבנה כפי שהוגדר קודם.
• במקרה של "שליש ראשון" (Px <= Wx/3): המבנה בנוי כך:
    B -> G -> F -> D -> E -> C -> A.
    כאשר B ו-A נמצאים בגובה 0, G, D, C נמצאים בגובה Hy, ו-F ו-E בגובה 0.
"""

import pandas as pd
import math
import os
import matplotlib.pyplot as plt
import time
"""
start_time = time.time()

def polar_angle_deg(x1, y1, x2, y2):
#פונקציה להחזרת הזווית בין שתי נקודות במעלות
    angle = math.degrees(math.atan2(y2 - y1, x2 - x1))
    if angle < 0:
        angle += 360
    return angle


# קריאת הנתונים מקובץ data2.csv
df = pd.read_csv("data2.csv")

# יצירת תיקייה לשמירת הגרפים עבור TRUSS2
output_dir = "graphs2"
os.makedirs(output_dir, exist_ok=True)

beams_data = []  # נתונים עבור כל קורה
connections_data = []  # נתונים עבור כל חיבור

# עיבוד עבור 1000 קורות ראשונים
for beam_index, beam_id in enumerate(df["ID"].unique()[:9999], start=1):
    plt.figure(figsize=(8, 8))

    # שליפת נתוני הקורה
    row = df[df["ID"] == beam_id].iloc[0]
    wx = row["Wx"]
    hy = row["Hy"]
    px = row["Px"]
    py = row["Py"]  # py צפוי להיות Hy

    # קודקודים בסיסיים:
    A = (0, 0)  # תמיכה שמאלית
    B = (wx, 0)  # תמיכה ימנית
    C = (px, hy)  # נקודת הלחץ (בגובה Hy)

    nodes = {}  # מילון לקודקודים
    connections = []  # רשימת חיבורים (קשתות)

    if px >= (2 * wx / 3):
        # תרחיש "שליש שלישי" – כמו בקוד הקודם
        D = (hy, hy)
        E = (hy, 0)
        F = (wx - hy, hy)
        G = (wx - hy, 0)

        nodes["A"] = A
        nodes["D"] = D
        nodes["E"] = E
        nodes["F"] = F
        nodes["G"] = G
        nodes["C"] = C
        nodes["B"] = B

        connections = [
            ("A", "D"),  # קטע בזווית 45°
            ("D", "E"),  # קטע אנכי
            ("E", "F"),  # קטע אלכסוני
            ("F", "G"),  # קטע אנכי
            ("G", "C"),  # קטע אלכסוני עד נקודת הלחץ
            ("C", "B")  # חיבור לתמיכה הימנית
        ]

        # קורות מחברות:
        bottom_nodes = [A, E, G, B]  # כל הקודקודים בגובה 0
        top_nodes = [D, F, C]  # כל הקודקודים בגובה Hy
    elif px <= (wx / 3):
        # תרחיש "שליש ראשון" – על פי ההנחיות:
        # B נמצא בצד ימין למטה, A בצד שמאל למטה, C נקודת הלחץ (בגובה Hy)
        # הגדרת שאר הקודקודים:
        # B = (wx, 0)
        # G = (Wx - hy, hy) – קטע בזווית 45° מ-B
        G = (wx - hy, hy)
        # F = (Wx - hy, 0) – יורדים אנכית מ-G
        F = (wx - hy, 0)
        # D = (Wx - 2*hy, hy) – קטע בזווית 45° מ-F (בכיוון שמאלה)
        D = (wx - 2 * hy, hy)
        # E = (Wx - 2*hy, 0) – יורדים אנכית מ-D
        E = (wx - 2 * hy, 0)

        nodes["B"] = B
        nodes["G"] = G
        nodes["F"] = F
        nodes["D"] = D
        nodes["E"] = E
        nodes["C"] = C
        nodes["A"] = A

        # סדר החיבורים: מתחילים מ-B, ועוברים לפי ההנחיות עד A
        connections = [
            ("B", "G"),  # 45° מ-B לגובה Hy
            ("G", "F"),  # אנכי מ-G למטה
            ("F", "D"),  # 45° מ-F לגובה Hy
            ("D", "E"),  # אנכי מ-D למטה
            ("E", "C"),  # קטע אלכסוני עד נקודת הלחץ
            ("C", "A")  # קטע אלכסוני עד התמיכה השמאלית
        ]

        # קורות מחברות: מחברים את כל הקודקודים התחתונים (בגובה 0) ואת כל הקודקודים העליונים (בגובה Hy)
        bottom_nodes = [A, E, F, B]  # נמיינים לפי סדר אופקי (A – E – F – B)
        top_nodes = [C, D, G]  # נמיינים לפי סדר אופקי (C, D, G) – תלוי ב-Px; כאן C נמצא משמאל
    else:
        # תרחיש ברירת מחדל – נשתמש בהגדרות כפי ב"שליש שלישי"
        D = (hy, hy)
        E = (hy, 0)
        F = (wx - hy, hy)
        G = (wx - hy, 0)

        nodes["A"] = A
        nodes["D"] = D
        nodes["E"] = E
        nodes["F"] = F
        nodes["G"] = G
        nodes["C"] = C
        nodes["B"] = B

        connections = [
            ("A", "D"),
            ("D", "E"),
            ("E", "F"),
            ("F", "G"),
            ("G", "C"),
            ("C", "B")
        ]

        bottom_nodes = [A, E, G, B]
        top_nodes = [D, F, C]

    # עיבוד החיבורים לציור והוספת נתונים
    connection_list = []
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

    # ציור הקשתות הראשיות
    for (start, end, angle) in connection_list:
        x1, y1 = nodes[start]
        x2, y2 = nodes[end]
        plt.plot([x1, x2], [y1, y2], 'bo-', lw=2)
        mid_x = (x1 + x2) / 2
        mid_y = (y1 + y2) / 2
        plt.text(mid_x, mid_y, f"{round(angle, 1)}°", color='red', fontsize=10,
                 bbox=dict(facecolor='white', alpha=0.6, edgecolor='none'))

    # ציור קודקודים עם תוויות
    for label, (x, y) in nodes.items():
        plt.plot(x, y, 'ks', markersize=8)
        plt.text(x, y, f" {label}", fontsize=12, color='purple')

    # ציור קורות המחברות – באותו צבע (למשל, קווים מנוקדים שחורים)
    bottom_x = [pt[0] for pt in bottom_nodes]
    bottom_y = [pt[1] for pt in bottom_nodes]
    plt.plot(bottom_x, bottom_y, 'k--', lw=2, label="קורה תחתונה")

    top_x = [pt[0] for pt in top_nodes]
    top_y = [pt[1] for pt in top_nodes]
    plt.plot(top_x, top_y, 'k--', lw=2, label="קורה עליונה")

    plt.title(f"Beam {beam_id} - TRUSS2")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.axis('equal')
    plt.grid(True)
    plt.legend()

    # שמירת הגרף
    plot_filename = os.path.join(output_dir, f"beam_{beam_index}.png")
    plt.savefig(plot_filename)
    plt.close()
    
    beams_data.append({
        "beam_id": beam_id,
        "width": wx,
        "height": hy,
        "load_x": px,
        "load_val": py,
        "nodes": nodes
    })

# שמירת הנתונים לקבצי CSV
beams_df = pd.DataFrame(beams_data)
beams_df.to_csv("beams_with_conditions2.csv", index=False)

connections_df = pd.DataFrame(connections_data)
connections_df.to_csv("connections_with_conditions2.csv", index=False)

end_time = time.time()
elapsed_time = end_time - start_time
print(f"הזמן שלקח לבלוק הקוד לרוץ: {elapsed_time:.2f} שניות")
print("✅ קובץ 'beams_with_conditions2.csv' נוצר בהצלחה!")
print("✅ קובץ 'connections_with_conditions2.csv' נוצר בהצלחה!")
print("✅ 5 גרפים נשמרו בתיקיית 'graphs2'.")
"""


import pandas as pd
import math
import time

start_time = time.time()

def polar_angle_deg(x1, y1, x2, y2):
    angle = math.degrees(math.atan2(y2 - y1, x2 - x1))
    if angle < 0:
        angle += 360
    return angle

df = pd.read_csv("data2.csv")

beams_data = []
connections_data = []

for beam_index, beam_id in enumerate(df["ID"].unique()[:9999], start=1):
    row = df[df["ID"] == beam_id].iloc[0]
    wx = row["Wx"]
    hy = row["Hy"]
    px = row["Px"]
    py = row["Py"]

    A = (0, 0)
    B = (wx, 0)
    C = (px, hy)

    nodes = {}
    connections = []

    if px >= (2 * wx / 3):
        D = (hy, hy)
        E = (hy, 0)
        F = (wx - hy, hy)
        G = (wx - hy, 0)

        nodes = {"A": A, "B": B, "C": C, "D": D, "E": E, "F": F, "G": G}
        connections = [("A", "D"), ("D", "E"), ("E", "F"), ("F", "G"), ("G", "C"), ("C", "B")]

        bottom_nodes = [A, E, G, B]
        top_nodes = [D, F, C]
    elif px <= (wx / 3):
        G = (wx - hy, hy)
        F = (wx - hy, 0)
        D = (wx - 2 * hy, hy)
        E = (wx - 2 * hy, 0)

        nodes = {"A": A, "B": B, "C": C, "D": D, "E": E, "F": F, "G": G}
        connections = [("B", "G"), ("G", "F"), ("F", "D"), ("D", "E"), ("E", "C"), ("C", "A")]

        bottom_nodes = [A, E, F, B]
        top_nodes = [C, D, G]
    else:
        D = (hy, hy)
        E = (hy, 0)
        F = (wx - hy, hy)
        G = (wx - hy, 0)

        nodes = {"A": A, "B": B, "C": C, "D": D, "E": E, "F": F, "G": G}
        connections = [("A", "D"), ("D", "E"), ("E", "F"), ("F", "G"), ("G", "C"), ("C", "B")]

        bottom_nodes = [A, E, G, B]
        top_nodes = [D, F, C]

    for (start, end) in connections:
        x1, y1 = nodes[start]
        x2, y2 = nodes[end]
        angle = polar_angle_deg(x1, y1, x2, y2)
        connections_data.append({
            "beam_id": beam_id,
            "connection": f"{start}-{end}",
            "start_x": x1,
            "start_y": y1,
            "end_x": x2,
            "end_y": y2,
            "angle_deg": round(angle, 1)
        })

    beams_data.append({
        "beam_id": beam_id,
        "width": wx,
        "height": hy,
        "load_x": px,
        "load_val": py,
        "nodes": nodes
    })

# שמירת הקבצים
pd.DataFrame(beams_data).to_csv("beams_with_conditions2.csv", index=False)
pd.DataFrame(connections_data).to_csv("connections_with_conditions2.csv", index=False)

elapsed_time = time.time() - start_time
print(f"הקוד הסתיים תוך {elapsed_time:.2f} שניות")
