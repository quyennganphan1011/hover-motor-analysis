import pandas as pd


# ============================================================
# CONFIG
# ============================================================

FILE = "hover_actuator_outputs_1.csv"

# Timestamp gốc của vehicle_local_position
FLIGHT_START_TIMESTAMP = 63781075

# Các đoạn hover theo thời gian tương đối của flight
HOVERS = {
    "H1": (62.10, 119.41),
    "H2": (148.40, 197.40),
    "H3": (222.81, 247.81),
    "H4": (261.01, 273.10),
    "H5": (273.61, 302.21),
}


# ============================================================
# READ DATA
# ============================================================

print("Reading actuator data...")

df = pd.read_csv(FILE)

print(f"Rows: {len(df)}")

# Timestamp PX4: microseconds
df["time_s"] = (
    df["timestamp"] - FLIGHT_START_TIMESTAMP
) / 1e6


# ============================================================
# EXTRACT HOVER DATA
# ============================================================

for hover_name, (start, end) in HOVERS.items():

    mask = (
        (df["time_s"] >= start)
        & (df["time_s"] <= end)
    )

    hover_df = df.loc[mask].copy()

    print("\n" + "=" * 70)
    print(f"{hover_name}: {start:.2f} -> {end:.2f} s")
    print(f"Rows: {len(hover_df)}")

    if len(hover_df) == 0:
        print("WARNING: No data!")
        continue

    # --------------------------------------------------------
    # 4 motor outputs
    # --------------------------------------------------------

    for motor in range(4):

        col = f"output[{motor}]"

        pwm = hover_df[col]

        # Chỉ lấy giá trị PWM hợp lệ
        valid = pwm > 0

        if valid.sum() == 0:
            print(f"\nMotor {motor + 1}: NO VALID PWM DATA")
            continue

        print(f"\nMotor {motor + 1}")

        print(f"  PWM mean : {pwm[valid].mean():.1f} us")
        print(f"  PWM min  : {pwm[valid].min():.1f} us")
        print(f"  PWM max  : {pwm[valid].max():.1f} us")


print("\nDone.")