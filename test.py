# import pandas as pd
# import numpy as np

# # ============================================================
# # CONFIG
# # ============================================================

# POS_FILE = "hover_vehicle_local_position_0.csv"
# ESC_FILE = "hover_esc_status_0.csv"

# # Chỉ phân tích 1 motor
# # 0 = esc[0], 1 = esc[1], ...
# MOTOR_INDEX = 0

# SEARCH_START = 3.0
# SEARCH_END = 8.0

# VZ_THRESHOLD = -0.15
# DIST_INCREASE_THRESHOLD = 0.15


# # ============================================================
# # LOAD
# # ============================================================

# pos = pd.read_csv(POS_FILE)
# esc = pd.read_csv(ESC_FILE)

# pos = pos.sort_values("timestamp").reset_index(drop=True)
# esc = esc.sort_values("timestamp").reset_index(drop=True)


# # ============================================================
# # TIME
# # ============================================================

# t0 = pos["timestamp"].iloc[0]

# pos["time_s"] = (
#     pos["timestamp"] - t0
# ) / 1e6

# esc["time_s"] = (
#     esc["timestamp"] - t0
# ) / 1e6


# # ============================================================
# # POSITION SMOOTHING
# # ============================================================

# pos["vz_smooth"] = (
#     pos["vz"]
#     .rolling(5, center=True, min_periods=1)
#     .median()
# )

# pos["dist_bottom_smooth"] = (
#     pos["dist_bottom"]
#     .rolling(5, center=True, min_periods=1)
#     .median()
# )


# # ============================================================
# # FIND TAKEOFF
# # ============================================================

# search = pos[
#     (pos["time_s"] >= SEARCH_START) &
#     (pos["time_s"] <= SEARCH_END)
# ].copy()

# baseline = pos[
#     (pos["time_s"] >= SEARCH_START) &
#     (pos["time_s"] <= SEARCH_START + 1)
# ]

# baseline_dist = baseline["dist_bottom"].median()

# search["dist_increase"] = (
#     search["dist_bottom_smooth"] - baseline_dist
# )

# search["takeoff_condition"] = (
#     (search["vz_smooth"] < VZ_THRESHOLD) &
#     (search["dist_increase"] > DIST_INCREASE_THRESHOLD)
# )


# # Lấy sample đầu tiên thỏa điều kiện
# takeoff_candidates = search[
#     search["takeoff_condition"]
# ]

# if takeoff_candidates.empty:

#     print("Không tìm thấy takeoff.")

# else:

#     takeoff = takeoff_candidates.iloc[0]

#     takeoff_time = takeoff["time_s"]


#     # ========================================================
#     # MOTOR COLUMN
#     # ========================================================

#     rpm_col = f"esc[{MOTOR_INDEX}].esc_rpm"


#     # ========================================================
#     # MOTOR DATA NEAREST TAKEOFF
#     # ========================================================

#     esc["time_diff"] = abs(
#         esc["time_s"] - takeoff_time
#     )

#     motor_data = esc.loc[
#         esc["time_diff"].idxmin()
#     ]


#     # ========================================================
#     # RESULT
#     # ========================================================

#     print("\n" + "=" * 60)
#     print("TAKEOFF")
#     print("=" * 60)

#     print(
#         f"Takeoff time : {takeoff_time:.6f} s"
#     )

#     print(
#         f"Z            : {takeoff['z']:.6f} m"
#     )

#     print(
#         f"VZ           : {takeoff['vz']:.6f} m/s"
#     )

#     print(
#         f"Dist bottom  : "
#         f"{takeoff['dist_bottom']:.6f} m"
#     )


#     print("\n" + "=" * 60)
#     print(f"MOTOR {MOTOR_INDEX + 1}")
#     print("=" * 60)

#     print(
#         f"ESC column   : {rpm_col}"
#     )

#     print(
#         f"ESC time     : "
#         f"{motor_data['time_s']:.6f} s"
#     )

#     print(
#         f"Time diff    : "
#         f"{motor_data['time_diff']:.6f} s"
#     )

#     print(
#         f"RPM          : "
#         f"{motor_data[rpm_col]:.1f}"
#     )


#     # ========================================================
#     # DATA AROUND TAKEOFF - ONLY ONE MOTOR
#     # ========================================================

#     print("\n" + "=" * 60)
#     print("MOTOR DATA AROUND TAKEOFF")
#     print("=" * 60)

#     window = esc[
#         (esc["time_s"] >= takeoff_time - 0.5) &
#         (esc["time_s"] <= takeoff_time + 1.0)
#     ].copy()

#     print(
#         window[
#             ["time_s", rpm_col]
#         ].to_string(index=False)
#     )

import pandas as pd

df = pd.read_csv("hover_vehicle_local_position_0.csv")

# timestamp tuyệt đối → giây
df["timestamp_s"] = df["timestamp"] / 1e6

# lấy các dòng quanh 1:07–1:09
x = df[
    (df["timestamp_s"] >= 67) &
    (df["timestamp_s"] <= 69)
]

print(x[[
    "timestamp",
    "timestamp_s",
    "z",
    "vz",
    "dist_bottom"
]].to_string(index=False))