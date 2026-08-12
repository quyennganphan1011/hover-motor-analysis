import pandas as pd
import numpy as np
from scipy.stats import linregress


FILE = "hover_binned_characteristics.csv"

df = pd.read_csv(FILE)

results = []


for hover in sorted(df["hover"].unique()):

    for motor in sorted(df["motor"].unique()):

        data = df[
            (df["hover"] == hover) &
            (df["motor"] == motor)
        ].copy()

        # Cần ít nhất 3 điểm
        if len(data) < 3:
            continue

        pwm = data["pwm_mean"].values

        # =====================================================
        # PWM -> RPM
        # =====================================================

        rpm = data["rpm_mean"].values

        rpm_fit = linregress(pwm, rpm)

        # =====================================================
        # PWM -> CURRENT
        # =====================================================

        current = data["current_mean"].values

        current_fit = linregress(pwm, current)

        # =====================================================
        # PWM -> POWER
        # =====================================================

        power = data["power_mean"].values

        power_fit = linregress(pwm, power)

        results.append({
            "hover": hover,
            "motor": motor,

            "samples": len(data),

            # RPM characteristic
            "rpm_slope": rpm_fit.slope,
            "rpm_intercept": rpm_fit.intercept,
            "rpm_R2": rpm_fit.rvalue ** 2,

            # Current characteristic
            "current_slope": current_fit.slope,
            "current_R2": current_fit.rvalue ** 2,

            # Power characteristic
            "power_slope": power_fit.slope,
            "power_R2": power_fit.rvalue ** 2,

            # Operating range
            "pwm_min": pwm.min(),
            "pwm_max": pwm.max(),

            "rpm_min": rpm.min(),
            "rpm_max": rpm.max(),

            "current_min": current.min(),
            "current_max": current.max(),

            "power_min": power.min(),
            "power_max": power.max(),
        })


result = pd.DataFrame(results)


# ============================================================
# SAVE
# ============================================================

result.to_csv(
    "hover_characteristic_coefficients.csv",
    index=False
)


# ============================================================
# PRINT
# ============================================================

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)

print("\n")
print("=" * 100)
print("PWM -> RPM CHARACTERISTIC")
print("=" * 100)

print(
    result[
        [
            "hover",
            "motor",
            "rpm_slope",
            "rpm_R2",
            "pwm_min",
            "pwm_max",
            "rpm_min",
            "rpm_max",
        ]
    ].to_string(index=False)
)


print("\n")
print("=" * 100)
print("PWM -> CURRENT CHARACTERISTIC")
print("=" * 100)

print(
    result[
        [
            "hover",
            "motor",
            "current_slope",
            "current_R2",
            "current_min",
            "current_max",
        ]
    ].to_string(index=False)
)


print("\n")
print("=" * 100)
print("PWM -> POWER CHARACTERISTIC")
print("=" * 100)

print(
    result[
        [
            "hover",
            "motor",
            "power_slope",
            "power_R2",
            "power_min",
            "power_max",
        ]
    ].to_string(index=False)
)


# ============================================================
# AVERAGE BY MOTOR
# ============================================================

motor_summary = (
    result
    .groupby("motor")
    .agg(
        rpm_slope_mean=("rpm_slope", "mean"),
        rpm_slope_std=("rpm_slope", "std"),
        rpm_R2_mean=("rpm_R2", "mean"),

        current_slope_mean=("current_slope", "mean"),
        current_slope_std=("current_slope", "std"),
        current_R2_mean=("current_R2", "mean"),

        power_slope_mean=("power_slope", "mean"),
        power_slope_std=("power_slope", "std"),
        power_R2_mean=("power_R2", "mean"),
    )
    .reset_index()
)


print("\n")
print("=" * 100)
print("AVERAGE CHARACTERISTICS BY MOTOR")
print("=" * 100)

print(
    motor_summary.to_string(index=False)
)


motor_summary.to_csv(
    "motor_characteristic_summary.csv",
    index=False
)


print("\n")
print("Saved:")
print("  hover_characteristic_coefficients.csv")
print("  motor_characteristic_summary.csv")
print("\nDone.")