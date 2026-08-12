import pandas as pd
import numpy as np


# ============================================================
# CONFIG
# ============================================================

ESC_FILE = "hover_esc_status_0.csv"
ACT_FILE = "hover_actuator_outputs_1.csv"

# Timestamp gốc của flight
FLIGHT_START_TIMESTAMP = 63781075

# Các khoảng hover đã xác định
HOVERS = {
    "H1": (62.10, 119.41),
    "H2": (148.40, 197.40),
    "H3": (222.81, 247.81),
    "H4": (261.01, 273.10),
    "H5": (273.61, 302.21),
}


# ============================================================
# READ
# ============================================================

print("Reading ESC...")
esc = pd.read_csv(ESC_FILE)

print("Reading actuator...")
act = pd.read_csv(ACT_FILE)


# ============================================================
# TIMESTAMP
# ============================================================

esc["time_s"] = (
    esc["timestamp"] - FLIGHT_START_TIMESTAMP
) / 1e6

act["time_s"] = (
    act["timestamp"] - FLIGHT_START_TIMESTAMP
) / 1e6


# ============================================================
# KEEP ONLY REQUIRED COLUMNS
# ============================================================

esc_data = pd.DataFrame({
    "timestamp": esc["timestamp"],
    "time_s": esc["time_s"],

    "rpm_m1": esc["esc[0].esc_rpm"],
    "voltage_m1": esc["esc[0].esc_voltage"],
    "current_m1": esc["esc[0].esc_current"],

    "rpm_m2": esc["esc[1].esc_rpm"],
    "voltage_m2": esc["esc[1].esc_voltage"],
    "current_m2": esc["esc[1].esc_current"],

    "rpm_m3": esc["esc[2].esc_rpm"],
    "voltage_m3": esc["esc[2].esc_voltage"],
    "current_m3": esc["esc[2].esc_current"],

    "rpm_m4": esc["esc[3].esc_rpm"],
    "voltage_m4": esc["esc[3].esc_voltage"],
    "current_m4": esc["esc[3].esc_current"],
})


act_data = pd.DataFrame({
    "act_timestamp": act["timestamp"],
    "act_time_s": act["time_s"],

    "pwm_m1": act["output[0]"],
    "pwm_m2": act["output[1]"],
    "pwm_m3": act["output[2]"],
    "pwm_m4": act["output[3]"],
})


# ============================================================
# SORT
# ============================================================

esc_data = esc_data.sort_values("timestamp")
act_data = act_data.sort_values("act_timestamp")


# ============================================================
# TIME SYNCHRONIZATION
# ============================================================

print("\nSynchronizing actuator with ESC...")


merged = pd.merge_asof(
    esc_data,
    act_data,
    left_on="timestamp",
    right_on="act_timestamp",
    direction="nearest",
    tolerance=100000,  # 100 ms
)


# ============================================================
# REMOVE UNMATCHED
# ============================================================

before = len(merged)

merged = merged.dropna(
    subset=[
        "pwm_m1",
        "pwm_m2",
        "pwm_m3",
        "pwm_m4",
    ]
)

after = len(merged)

print(f"ESC rows          : {before}")
print(f"Matched rows      : {after}")
print(f"Unmatched rows    : {before - after}")


# ============================================================
# POWER
# ============================================================

for motor in range(1, 5):

    merged[f"power_m{motor}"] = (
        merged[f"voltage_m{motor}"]
        * merged[f"current_m{motor}"]
    )


# ============================================================
# ASSIGN HOVER
# ============================================================

merged["hover"] = "NONE"

for name, (start, end) in HOVERS.items():

    mask = (
        (merged["time_s"] >= start)
        & (merged["time_s"] <= end)
    )

    merged.loc[mask, "hover"] = name


# ============================================================
# KEEP ONLY HOVER DATA
# ============================================================

hover_data = merged[
    merged["hover"] != "NONE"
].copy()


# ============================================================
# SAVE WIDE DATA
# ============================================================

wide_file = "hover_motor_data_wide.csv"

hover_data.to_csv(
    wide_file,
    index=False
)

print("\nSaved:")
print(wide_file)


# ============================================================
# CREATE LONG FORMAT
# ============================================================

long_rows = []

for _, row in hover_data.iterrows():

    for motor in range(1, 5):

        long_rows.append({
            "time_s": row["time_s"],
            "hover": row["hover"],
            "motor": motor,

            "pwm_us": row[f"pwm_m{motor}"],
            "rpm": row[f"rpm_m{motor}"],
            "voltage_v": row[f"voltage_m{motor}"],
            "current_a": row[f"current_m{motor}"],
            "power_w": row[f"power_m{motor}"],
        })


long_data = pd.DataFrame(long_rows)

long_file = "hover_motor_data.csv"

long_data.to_csv(
    long_file,
    index=False
)

print(long_file)


# ============================================================
# SUMMARY
# ============================================================

print("\n" + "=" * 70)
print("HOVER MOTOR DATA SUMMARY")
print("=" * 70)

summary = (
    long_data
    .groupby(["hover", "motor"])
    .agg(
        samples=("rpm", "count"),
        pwm_mean=("pwm_us", "mean"),
        rpm_mean=("rpm", "mean"),
        voltage_mean=("voltage_v", "mean"),
        current_mean=("current_a", "mean"),
        power_mean=("power_w", "mean"),
    )
    .reset_index()
)

print(summary.to_string(index=False))

print("\nDone.")