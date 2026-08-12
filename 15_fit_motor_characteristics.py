import pandas as pd
import numpy as np

FILE = "hover_motor_data.csv"

df = pd.read_csv(FILE)

print("=" * 80)
print("MOTOR PWM -> RPM REGRESSION")
print("=" * 80)

results = []

for motor in sorted(df["motor"].unique()):

    x = df[df["motor"] == motor].copy()

    # loại bỏ dữ liệu bất thường
    x = x[
        (x["pwm_us"] > 1300) &
        (x["rpm"] > 0)
    ].dropna(subset=["pwm_us", "rpm"])

    X = x["pwm_us"].values
    Y = x["rpm"].values

    # linear regression
    slope, intercept = np.polyfit(X, Y, 1)

    y_pred = slope * X + intercept

    ss_res = np.sum((Y - y_pred) ** 2)
    ss_tot = np.sum((Y - np.mean(Y)) ** 2)

    r2 = 1 - ss_res / ss_tot

    residual = Y - y_pred

    results.append({
        "motor": motor,
        "samples": len(x),
        "pwm_min": X.min(),
        "pwm_max": X.max(),
        "rpm_min": Y.min(),
        "rpm_max": Y.max(),
        "slope_rpm_per_us": slope,
        "intercept": intercept,
        "r2": r2,
        "residual_std_rpm": np.std(residual),
    })

result = pd.DataFrame(results)

print(
    result.round(4).to_string(index=False)
)

result.to_csv(
    "motor_pwm_rpm_regression.csv",
    index=False
)

print("\nSaved:")
print("motor_pwm_rpm_regression.csv")
