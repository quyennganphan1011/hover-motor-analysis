import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("hover_motor_data.csv")

# ============================================================
# 1. PWM -> RPM
# ============================================================

for motor in range(1, 5):

    plt.figure(figsize=(9, 6))

    for hover in sorted(df["hover"].unique()):

        d = df[
            (df["motor"] == motor) &
            (df["hover"] == hover)
        ]

        plt.scatter(
            d["pwm_us"],
            d["rpm"],
            s=3,
            alpha=0.25,
            label=hover
        )

    plt.xlabel("PWM (us)")
    plt.ylabel("RPM")
    plt.title(f"Motor {motor}: PWM vs RPM")
    plt.grid(True)
    plt.legend()

    plt.tight_layout()

    plt.savefig(
        f"12_M{motor}_PWM_RPM.png",
        dpi=200
    )

    plt.close()


# ============================================================
# 2. PWM -> Current
# ============================================================

for motor in range(1, 5):

    plt.figure(figsize=(9, 6))

    for hover in sorted(df["hover"].unique()):

        d = df[
            (df["motor"] == motor) &
            (df["hover"] == hover)
        ]

        plt.scatter(
            d["pwm_us"],
            d["current_a"],
            s=3,
            alpha=0.25,
            label=hover
        )

    plt.xlabel("PWM (us)")
    plt.ylabel("Current (A)")
    plt.title(f"Motor {motor}: PWM vs Current")
    plt.grid(True)
    plt.legend()

    plt.tight_layout()

    plt.savefig(
        f"12_M{motor}_PWM_Current.png",
        dpi=200
    )

    plt.close()


# ============================================================
# 3. PWM -> Power
# ============================================================

for motor in range(1, 5):

    plt.figure(figsize=(9, 6))

    for hover in sorted(df["hover"].unique()):

        d = df[
            (df["motor"] == motor) &
            (df["hover"] == hover)
        ]

        plt.scatter(
            d["pwm_us"],
            d["power_w"],
            s=3,
            alpha=0.25,
            label=hover
        )

    plt.xlabel("PWM (us)")
    plt.ylabel("Power (W)")
    plt.title(f"Motor {motor}: PWM vs Power")
    plt.grid(True)
    plt.legend()

    plt.tight_layout()

    plt.savefig(
        f"12_M{motor}_PWM_Power.png",
        dpi=200
    )

    plt.close()


print("Done.")
print("Generated:")
print("  12_M1..M4_PWM_RPM.png")
print("  12_M1..M4_PWM_Current.png")
print("  12_M1..M4_PWM_Power.png")