import pandas as pd
import numpy as np

FILE = "motor_characteristics_binned.csv"

df = pd.read_csv(FILE)

# ============================================================
# COMMON PWM RANGE
# ============================================================

counts = (
    df.groupby("motor")["pwm_bin"]
    .agg(["min", "max"])
)

print("=" * 80)
print("PWM RANGE")
print("=" * 80)
print(counts)

common_min = df.groupby("motor")["pwm_bin"].min().max()
common_max = df.groupby("motor")["pwm_bin"].max().min()

print("\nCOMMON PWM RANGE:")
print(f"{common_min:.0f} -> {common_max:.0f} us")

# ============================================================
# COMMON PWM COMPARISON
# ============================================================

common = df[
    (df["pwm_bin"] >= common_min) &
    (df["pwm_bin"] <= common_max)
].copy()

rpm = common.pivot(
    index="pwm_bin",
    columns="motor",
    values="rpm_mean"
)

current = common.pivot(
    index="pwm_bin",
    columns="motor",
    values="current_mean"
)

power = common.pivot(
    index="pwm_bin",
    columns="motor",
    values="power_mean"
)

print("\n" + "=" * 80)
print("RPM AT COMMON PWM")
print("=" * 80)

print(rpm.round(1).to_string())

print("\n" + "=" * 80)
print("RPM SPREAD")
print("=" * 80)

rpm["spread"] = rpm.max(axis=1) - rpm.min(axis=1)

print(rpm[["spread"]].round(1).to_string())

# ============================================================
# NORMALIZED RPM
# ============================================================

rpm_only = rpm.drop(columns="spread")

rpm_norm = rpm_only.div(
    rpm_only.mean(axis=1),
    axis=0
) * 100

print("\n" + "=" * 80)
print("NORMALIZED RPM (%)")
print("=" * 80)

print(rpm_norm.round(2).to_string())

# ============================================================
# CURRENT
# ============================================================

print("\n" + "=" * 80)
print("CURRENT AT COMMON PWM")
print("=" * 80)

print(current.round(2).to_string())

# ============================================================
# POWER
# ============================================================

print("\n" + "=" * 80)
print("POWER AT COMMON PWM")
print("=" * 80)

print(power.round(2).to_string())

# ============================================================
# RPM / POWER
# ============================================================

eff = rpm_only / power

print("\n" + "=" * 80)
print("RPM / POWER")
print("=" * 3)
print(eff.round(3).to_string())

# ============================================================
# SAVE
# ============================================================

rpm_only.to_csv("motor_common_pwm_rpm.csv")
current.to_csv("motor_common_pwm_current.csv")
power.to_csv("motor_common_pwm_power.csv")
eff.to_csv("motor_common_pwm_rpm_per_watt.csv")

print("\nSaved:")
print("motor_common_pwm_rpm.csv")
print("motor_common_pwm_current.csv")
print("motor_common_pwm_power.csv")
print("motor_common_pwm_rpm_per_watt.csv")
