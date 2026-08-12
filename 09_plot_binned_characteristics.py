import pandas as pd
import matplotlib.pyplot as plt


FILE = "hover_binned_characteristics.csv"

df = pd.read_csv(FILE)


# ============================================================
# 1. PWM -> RPM
# ============================================================

plt.figure(figsize=(12, 7))

for motor in range(1, 5):

    data = df[df["motor"] == motor]

    plt.plot(
        data["pwm_mean"],
        data["rpm_mean"],
        marker="o",
        markersize=3,
        linewidth=1.5,
        label=f"Motor {motor}"
    )

plt.xlabel("PWM (µs)")
plt.ylabel("RPM")
plt.title("Flight Test Characteristic: PWM vs RPM")
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.savefig(
    "09_flight_PWM_RPM.png",
    dpi=200
)

plt.show()


# ============================================================
# 2. PWM -> CURRENT
# ============================================================

plt.figure(figsize=(12, 7))

for motor in range(1, 5):

    data = df[df["motor"] == motor]

    plt.plot(
        data["pwm_mean"],
        data["current_mean"],
        marker="o",
        markersize=3,
        linewidth=1.5,
        label=f"Motor {motor}"
    )

plt.xlabel("PWM (µs)")
plt.ylabel("Current (A)")
plt.title("Flight Test Characteristic: PWM vs Current")
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.savefig(
    "09_flight_PWM_Current.png",
    dpi=200
)

plt.show()


# ============================================================
# 3. PWM -> POWER
# ============================================================

plt.figure(figsize=(12, 7))

for motor in range(1, 5):

    data = df[df["motor"] == motor]

    plt.plot(
        data["pwm_mean"],
        data["power_mean"],
        marker="o",
        markersize=3,
        linewidth=1.5,
        label=f"Motor {motor}"
    )

plt.xlabel("PWM (µs)")
plt.ylabel("Input Power (W)")
plt.title("Flight Test Characteristic: PWM vs Input Power")
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.savefig(
    "09_flight_PWM_Power.png",
    dpi=200
)

plt.show()


# ============================================================
# 4. SAVE SEPARATE HOVER PLOTS
# ============================================================

for hover in sorted(df["hover"].unique()):

    data_hover = df[df["hover"] == hover]

    # -------------------------
    # PWM - RPM
    # -------------------------

    plt.figure(figsize=(12, 7))

    for motor in range(1, 5):

        data = data_hover[
            data_hover["motor"] == motor
        ]

        plt.plot(
            data["pwm_mean"],
            data["rpm_mean"],
            marker="o",
            markersize=3,
            linewidth=1.5,
            label=f"Motor {motor}"
        )

    plt.xlabel("PWM (µs)")
    plt.ylabel("RPM")
    plt.title(f"{hover}: PWM vs RPM")
    plt.grid(True)
    plt.legend()

    plt.tight_layout()

    plt.savefig(
        f"09_{hover}_PWM_RPM.png",
        dpi=200
    )

    plt.close()


print("=" * 70)
print("PLOTS CREATED")
print("=" * 70)

print("09_flight_PWM_RPM.png")
print("09_flight_PWM_Current.png")
print("09_flight_PWM_Power.png")

for hover in sorted(df["hover"].unique()):
    print(f"09_{hover}_PWM_RPM.png")

print("\nDone.")