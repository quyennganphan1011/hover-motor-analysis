import pandas as pd
import numpy as np


INPUT = "hover_motor_data.csv"
OUTPUT = "hover_binned_characteristics.csv"

# Kích thước bin PWM
BIN_SIZE = 10


# ============================================================
# READ
# ============================================================

df = pd.read_csv(INPUT)

df = df.dropna(
    subset=[
        "pwm_us",
        "rpm",
        "voltage_v",
        "current_a",
        "power_w",
    ]
)

df = df[df["motor"].isin([1, 2, 3, 4])].copy()


# ============================================================
# CREATE PWM BIN
# ============================================================

df["pwm_bin"] = (
    np.floor(df["pwm_us"] / BIN_SIZE)
    * BIN_SIZE
)


# ============================================================
# GROUP
# ============================================================

result = (
    df.groupby(
        ["hover", "motor", "pwm_bin"]
    )
    .agg(
        samples=("rpm", "count"),

        pwm_mean=("pwm_us", "mean"),

        rpm_mean=("rpm", "mean"),
        rpm_std=("rpm", "std"),

        voltage_mean=("voltage_v", "mean"),

        current_mean=("current_a", "mean"),
        current_std=("current_a", "std"),

        power_mean=("power_w", "mean"),
        power_std=("power_w", "std"),
    )
    .reset_index()
)


# ============================================================
# REMOVE VERY SMALL GROUPS
# ============================================================

result = result[
    result["samples"] >= 5
].copy()


# ============================================================
# SORT
# ============================================================

result = result.sort_values(
    ["hover", "motor", "pwm_bin"]
)


# ============================================================
# SAVE
# ============================================================

result.to_csv(
    OUTPUT,
    index=False
)


print("=" * 70)
print("BINNED CHARACTERISTICS")
print("=" * 70)

print("Input rows :", len(df))
print("Output rows:", len(result))

print("\nColumns:")
print(result.columns.tolist())

print("\nFirst rows:")
print(
    result.head(20)
    .to_string(index=False)
)

print("\nSaved:")
print(OUTPUT)

print("\nDone.")