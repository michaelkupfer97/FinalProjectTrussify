#import pandas as pd
import matplotlib.pyplot as plt
import os

# קריאת הנתונים מהקובץ המקורי
#df = pd.read_csv("data.csv")  # ודא שהקובץ נמצא באותה תיקייה

# יצירת DataFrame חדש עבור beams
#beams = []

#for _, row in df.iterrows():
   # beam_id = row["ID"]
  #  wx = row["Wx"]
 #   hy = row["Hy"]
#    px = row["Px"]
#    py = row["Py"]

    # הנקודות של הקורה
    #support_left = (0, 0)  # נקודת תמיכה שמאלית
   # load_point = (px, py)  # נקודת עומס
    #support_right = (wx, 0)  # נקודת תמיכה ימנית

    # הוספת שתי הקורות לרשימה
  #  beams.append([beam_id, *support_left, *load_point])
 #   beams.append([beam_id, *load_point, *support_right])

# שמירת הנתונים החדשים כ-CSV
#beams_df = pd.DataFrame(beams, columns=["ID", "X1", "Y1", "X2", "Y2"])
#beams_df.to_csv("beams.csv", index=False)
"""""""""
# ================================
# 🎨 יצירת 5 גרפים נפרדים
output_dir = "plots"
os.makedirs(output_dir, exist_ok=True)

for beam_index, beam_id in enumerate(beams_df["ID"].unique()[:9999], start=1):
    plt.figure(figsize=(6, 6))

    # נתוני השורה מהקובץ המקורי
    row = df[df["ID"] == beam_id].iloc[0]
    wx, hy, px, py = row["Wx"], row["Hy"], row["Px"], row["Py"]

    # מסגרת מלבנית אדומה
    plt.plot([0, wx, wx, 0, 0], [0, 0, hy, hy, 0], 'r-', linewidth=2)

    # ציור הקורות המשולשות בכחול
    beam_rows = beams_df[beams_df["ID"] == beam_id]
    for _, beam in beam_rows.iterrows():
        x_values = [beam["X1"], beam["X2"]]
        y_values = [beam["Y1"], beam["Y2"]]
        plt.plot(x_values, y_values, 'bo-', linewidth=2)

    # 🔵 קו תחתון כחול בין שתי נקודות התמיכה
    plt.plot([0, wx], [0, 0], 'b-', linewidth=2)

    # הגדרות גרף
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.title(f"Beam {beam_id}")

    # שמירת הגרף לקובץ
    file_name = os.path.join(output_dir, f"beam_{beam_index}.png")
    plt.savefig(file_name)
    plt.close()
"""""
#print("✅ קובץ 'beams.csv' נוצר בהצלחה!")
#print("✅ 5 גרפים נשמרו בתיקיית 'plots' בשם beam_1.png, beam_2.png וכו'.")




import pandas as pd
import math

# קריאת הדאטה הבסיסית
df = pd.read_csv("data.csv")

# פונקציה לחישוב זווית בין שתי נקודות
def polar_angle_deg(x1, y1, x2, y2):
    angle = math.degrees(math.atan2(y2 - y1, x2 - x1))
    if angle < 0:
        angle += 360
    return angle

# רשימת חיבורים
connections_data = []

for _, row in df.iterrows():
    beam_id = row["ID"]
    wx, hy, px, py = row["Wx"], row["Hy"], row["Px"], row["Py"]

    # שלוש נקודות בסיסיות
    A = (0, 0)       # תמיכה שמאלית
    B = (wx, 0)      # תמיכה ימנית
    C = (px, hy)     # נקודת לחץ עליונה

    nodes = {
        "A": A,
        "B": B,
        "C": C,
    }

    # שני חיבורים בלבד: A→C ו-B→C
    connections = [("A", "C"), ("B", "C")]

    for start, end in connections:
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

# שמירת הקובץ
connections_df = pd.DataFrame(connections_data)
connections_df.to_csv("connections_with_conditions_base.csv", index=False)

print("✅ נוצר connections_with_conditions_base.csv בהצלחה!")
