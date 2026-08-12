import pandas as pd
import numpy as np

FILE = "hover_motor_data.csv"

df = pd.read_csv(FILE)

# ------------------------------------------------------------
# PWM BIN
# ------------------------------------------------------------

BIN = 10

df["pwm_bin"] = (
    np.round(df["pwm_us"] / BIN) * BIN
)

# ------------------------------------------------------------
# CHARACTERISTIC
# ------------------------------------------------------------

result = (
    df.groupby(["motor", "pwm_bin"])
    .agg(
        samples=("rpm", "size"),

        rpm_mean=("rpm", "mean"),
        rpm_std=("rpm", "std"),

        current_mean=("current_a", "mean"),
        current_std=("current_a", "std"),

        power_mean=("power_w", "mean"),
        power_std=("power_w", "std"),

        voltage_mean=("voltage_v", "mean"),
    )
    .reset_index()
)

# Remove bins with too few samples
result = result[result["samples"] >= 30]

result = result.sort_values(
    ["motor", "pwm_bin"]
)

result.to_csv(
    "motor_characteristics_binned.csv",
    index=False
)

print("=" * 80)
print("MOTOR CHARACTERISTICS")
print("=" * 80)

for motor in sorted(result["motor"].unique()):

    x = result[result["motor"] == motor]

    print(f"\nMOTOR {motor}")
    print("-" * 80)

    print(
        x[
            [
                "pwm_bin",
                "samples",
                "rpm_mean",
                "rpm_std",
                "current_mean",
                "power_mean",
            ]
        ]
        .round(2)
        .to_string(index=False)
    )

print("\nSaved:")
print("motor_characteristics_binned.csv")
