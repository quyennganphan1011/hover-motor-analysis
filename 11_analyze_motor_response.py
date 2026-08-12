import pandas as pd
import numpy as np

MOTOR_DATA = "hover_motor_data.csv"
CONTROL_DATA = "hover_actuator_motors_0.csv"

HOVERS = {
    "H1": (62.10, 119.41),
    "H2": (148.40, 197.40),
    "H3": (222.81, 247.81),
    "H4": (261.01, 273.10),
    "H5": (273.61, 302.21),
}

print("=" * 80)
print("11 - MOTOR RESPONSE ANALYSIS")
print("=" * 80)

# ------------------------------------------------------------
# READ
# ------------------------------------------------------------

motor = pd.read_csv(MOTOR_DATA)
control = pd.read_csv(CONTROL_DATA)

# ------------------------------------------------------------
# TIMESTAMP
# ------------------------------------------------------------

motor["time_s"] = motor["time_s"].astype(float)

control["time_s"] = control["timestamp"] / 1e6

# ------------------------------------------------------------
# PIVOT MOTOR DATA
# ------------------------------------------------------------

rpm = motor.pivot_table(
    index="time_s",
    columns="motor",
    values="rpm",
    aggfunc="mean"
)

pwm = motor.pivot_table(
    index="time_s",
    columns="motor",
    values="pwm_us",
    aggfunc="mean"
)

rpm.columns = [f"rpm_m{i}" for i in rpm.columns]
pwm.columns = [f"pwm_m{i}" for i in pwm.columns]

motor_wide = pd.concat([rpm, pwm], axis=1).reset_index()

# ------------------------------------------------------------
# CONTROL DATA
# ------------------------------------------------------------

control = control[
    ["time_s"] +
    [f"control[{i}]" for i in range(4)]
].copy()

control = control.rename(columns={
    "control[0]": "control_m1",
    "control[1]": "control_m2",
    "control[2]": "control_m3",
    "control[3]": "control_m4",
})

# ------------------------------------------------------------
# SORT
# ------------------------------------------------------------

motor_wide = motor_wide.sort_values("time_s")
control = control.sort_values("time_s")

# ------------------------------------------------------------
# SYNCHRONIZE
# ------------------------------------------------------------

merged = pd.merge_asof(
    motor_wide,
    control,
    on="time_s",
    direction="nearest",
    tolerance=0.02
)

merged = merged.dropna()

print(f"\nMatched rows: {len(merged):,}")

# ------------------------------------------------------------
# ASSIGN HOVER
# ------------------------------------------------------------

merged["hover"] = "NONE"

for name, (start, end) in HOVERS.items():
    mask = (
        (merged["time_s"] >= start) &
        (merged["time_s"] <= end)
    )
    merged.loc[mask, "hover"] = name

merged = merged[merged["hover"] != "NONE"].copy()

# ------------------------------------------------------------
# CORRELATION CONTROL → PWM → RPM
# ------------------------------------------------------------

print("\n" + "=" * 80)
print("CONTROL → PWM")
print("=" * 80)

for i in range(1, 5):

    r = merged[f"control_m{i}"].corr(
        merged[f"pwm_m{i}"]
    )

    print(f"M{i}: r = {r:.4f}")

print("\n" + "=" * 80)
print("PWM → RPM")
print("=" * 80)

for i in range(1, 5):

    r = merged[f"pwm_m{i}"].corr(
        merged[f"rpm_m{i}"]
    )

    print(f"M{i}: r = {r:.4f}")

# ------------------------------------------------------------
# HOVER SUMMARY
# ------------------------------------------------------------

print("\n" + "=" * 80)
print("HOVER MOTOR RESPONSE")
print("=" * 80)

rows = []

for hover in HOVERS:

    h = merged[merged["hover"] == hover]

    for i in range(1, 5):

        rows.append({
            "hover": hover,
            "motor": i,

            "control_mean":
                h[f"control_m{i}"].mean(),

            "control_std":
                h[f"control_m{i}"].std(),

            "pwm_mean":
                h[f"pwm_m{i}"].mean(),

            "pwm_std":
                h[f"pwm_m{i}"].std(),

            "rpm_mean":
                h[f"rpm_m{i}"].mean(),

            "rpm_std":
                h[f"rpm_m{i}"].std(),

            "pwm_rpm_corr":
                h[f"pwm_m{i}"].corr(
                    h[f"rpm_m{i}"]
                ),
        })

summary = pd.DataFrame(rows)

print(
    summary.round(4).to_string(index=False)
)

summary.to_csv(
    "motor_response_summary.csv",
    index=False
)

merged.to_csv(
    "hover_motor_response.csv",
    index=False
)

print("\nSaved:")
print("  motor_response_summary.csv")
print("  hover_motor_response.csv")