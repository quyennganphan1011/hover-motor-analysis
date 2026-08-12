import pandas as pd
import numpy as np

FILE = "hover_motor_data.csv"

df = pd.read_csv(FILE)

print("=" * 80)
print("CURRENT vs RPM")
print("=" * 80)

# RPM bins
BIN = 100

df["rpm_bin"] = (
    np.round(df["rpm"] / BIN) * BIN
)

result = (
    df.groupby(["motor", "rpm_bin"])
    .agg(
        samples=("rpm", "size"),
        rpm_mean=("rpm", "mean"),
        current_mean=("current_a", "mean"),
        current_std=("current_a", "std"),
        power_mean=("power_w", "mean"),
        pwm_mean=("pwm_us", "mean"),
    )
    .reset_index()
)

result = result[result["samples"] >= 30]

result = result.sort_values(
    ["rpm_bin", "motor"]
)

print(
    result.round(2).to_string(index=False)
)

result.to_csv(
    "motor_rpm_current_characteristics.csv",
    index=False
)

print("\nSaved:")
print("motor_rpm_current_characteristics.csv")
