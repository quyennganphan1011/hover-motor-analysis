import pandas as pd
import numpy as np

FILE = "hover_motor_data.csv"

df = pd.read_csv(FILE)

# ============================================================
# HOVER × MOTOR SUMMARY
# ============================================================

summary = (
    df.groupby(["hover", "motor"])
    .agg(
        pwm_mean=("pwm_us", "mean"),
        pwm_std=("pwm_us", "std"),
        rpm_mean=("rpm", "mean"),
        rpm_std=("rpm", "std"),
        current_mean=("current_a", "mean"),
        power_mean=("power_w", "mean"),
    )
    .reset_index()
)

# ============================================================
# PIVOT
# ============================================================

pwm = summary.pivot(
    index="hover",
    columns="motor",
    values="pwm_mean"
)

rpm = summary.pivot(
    index="hover",
    columns="motor",
    values="rpm_mean"
)

current = summary.pivot(
    index="hover",
    columns="motor",
    values="current_mean"
)

power = summary.pivot(
    index="hover",
    columns="motor",
    values="power_mean"
)

# ============================================================
# PWM IMBALANCE
# ============================================================

pwm["spread"] = pwm.max(axis=1) - pwm.min(axis=1)

pwm["mean"] = pwm[[1,2,3,4]].mean(axis=1)

for m in [1,2,3,4]:
    pwm[f"M{m}_error_pct"] = (
        (pwm[m] - pwm["mean"])
        / pwm["mean"]
        * 100
    )

# ============================================================
# RPM IMBALANCE
# ============================================================

rpm["spread"] = rpm.max(axis=1) - rpm.min(axis=1)

rpm["mean"] = rpm[[1,2,3,4]].mean(axis=1)

for m in [1,2,3,4]:
    rpm[f"M{m}_error_pct"] = (
        (rpm[m] - rpm["mean"])
        / rpm["mean"]
        * 100
    )

# ============================================================
# CURRENT IMBALANCE
# ============================================================

current["spread"] = current.max(axis=1) - current.min(axis=1)

# ============================================================
# POWER IMBALANCE
# ============================================================

power["spread"] = power.max(axis=1) - power.min(axis=1)

# ============================================================
# PRINT
# ============================================================

print("=" * 80)
print("PWM IMBALANCE")
print("=" * 80)

print(
    pwm[
        [
            1,2,3,4,
            "spread",
            "M1_error_pct",
            "M2_error_pct",
            "M3_error_pct",
            "M4_error_pct",
        ]
    ]
    .round(2)
    .to_string()
)

print("\n" + "=" * 80)
print("RPM IMBALANCE")
print("=" * 80)

print(
    rpm[
        [
            1,2,3,4,
            "spread",
            "M1_error_pct",
            "M2_error_pct",
            "M3_error_pct",
            "M4_error_pct",
        ]
    ]
    .round(2)
    .to_string()
)

print("\n" + "=" * 80)
print("CURRENT")
print("=" * 80)

print(current.round(2).to_string())

print("\n" + "=" * 80)
print("POWER")
print("=" * 80)

print(power.round(2).to_string())

# ============================================================
# SAVE
# ============================================================

summary.to_csv(
    "hover_motor_imbalance_summary.csv",
    index=False
)

print("\nSaved:")
print("hover_motor_imbalance_summary.csv")
