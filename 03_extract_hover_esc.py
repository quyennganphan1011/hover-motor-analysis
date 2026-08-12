import pandas as pd


# ============================================================
# CONFIG
# ============================================================

FILE = "hover_esc_status_0.csv"

# Các khoảng hover, tính theo thời gian tương đối của flight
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

print("Reading ESC data...")

df = pd.read_csv(FILE)

print(f"Rows: {len(df)}")

# Timestamp PX4: microseconds
# Đưa về giây và lấy thời điểm đầu log làm mốc 0
t = (df["timestamp"] - df["timestamp"].iloc[0]) / 1e6

df["time_s"] = t


# ============================================================
# EXTRACT HOVER DATA
# ============================================================

for hover_name, (start, end) in HOVERS.items():

    mask = (df["time_s"] >= start) & (df["time_s"] <= end)

    hover_df = df.loc[mask].copy()

    print("\n" + "=" * 70)
    print(f"{hover_name}: {start:.2f} -> {end:.2f} s")
    print(f"Rows: {len(hover_df)}")

    if len(hover_df) == 0:
        print("WARNING: No data!")
        continue

    # --------------------------------------------------------
    # ESC 1-4
    # --------------------------------------------------------

    for motor in range(4):

        rpm_col = f"esc[{motor}].esc_rpm"
        voltage_col = f"esc[{motor}].esc_voltage"
        current_col = f"esc[{motor}].esc_current"

        rpm = hover_df[rpm_col]
        voltage = hover_df[voltage_col]
        current = hover_df[current_col]

        # Chỉ lấy dữ liệu RPM > 0
        valid = rpm > 0

        if valid.sum() == 0:
            print(f"\nMotor {motor + 1}: NO VALID RPM DATA")
            continue

        print(f"\nMotor {motor + 1}")

        print(f"  RPM mean     : {rpm[valid].mean():.1f}")
        print(f"  RPM min      : {rpm[valid].min():.1f}")
        print(f"  RPM max      : {rpm[valid].max():.1f}")

        print(f"  Voltage mean : {voltage[valid].mean():.2f} V")

        print(f"  Current mean : {current[valid].mean():.2f} A")

        power = voltage[valid] * current[valid]

        print(f"  Power mean   : {power.mean():.2f} W")


print("\nDone.")