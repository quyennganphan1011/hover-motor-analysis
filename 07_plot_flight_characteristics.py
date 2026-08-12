import pandas as pd
import matplotlib.pyplot as plt


# ============================================================
# CONFIG
# ============================================================

FILE = "hover_motor_data.csv"


# ============================================================
# READ DATA
# ============================================================

print("Reading:", FILE)

df = pd.read_csv(FILE)

print("Rows:", len(df))
print("Columns:", df.columns.tolist())


# ============================================================
# CLEAN DATA
# ============================================================

df = df.dropna(
    subset=[
        "pwm_us",
        "rpm",
        "current_a",
        "power_w",
    ]
)

# Chỉ lấy dữ liệu motor 1-4
df = df[df["motor"].isin([1, 2, 3, 4])]


# ============================================================
# BASIC INFO
# ============================================================

print("\nMotor sample counts:")

print(
    df.groupby("motor")
      .size()
      .to_string()
)


# ============================================================
# 1. PWM - RPM
# ============================================================

plt.figure(figsize=(12, 7))

for motor in range(1, 5):

    data = df[df["motor"] == motor]

    plt.scatter(
        data["pwm_us"],
        data["rpm"],
        s=3,
        alpha=0.25,
        label=f"Motor {motor}"
    )

plt.xlabel("PWM (us)")
plt.ylabel("RPM")
plt.title("Flight Test: PWM vs RPM")
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.savefig(
    "flight_pwm_rpm.png",
    dpi=200
)

plt.show()


# ============================================================
# 2. PWM - CURRENT
# ============================================================

plt.figure(figsize=(12, 7))

for motor in range(1, 5):

    data = df[df["motor"] == motor]

    plt.scatter(
        data["pwm_us"],
        data["current_a"],
        s=3,
        alpha=0.25,
        label=f"Motor {motor}"
    )

plt.xlabel("PWM (us)")
plt.ylabel("Current (A)")
plt.title("Flight Test: PWM vs Current")
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.savefig(
    "flight_pwm_current.png",
    dpi=200
)

plt.show()


# ============================================================
# 3. PWM - POWER
# ============================================================

plt.figure(figsize=(12, 7))

for motor in range(1, 5):

    data = df[df["motor"] == motor]

    plt.scatter(
        data["pwm_us"],
        data["power_w"],
        s=3,
        alpha=0.25,
        label=f"Motor {motor}"
    )

plt.xlabel("PWM (us)")
plt.ylabel("Power (W)")
plt.title("Flight Test: PWM vs Power")
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.savefig(
    "flight_pwm_power.png",
    dpi=200
)

plt.show()


# ============================================================
# DONE
# ============================================================

print("\nSaved plots:")

print("  flight_pwm_rpm.png")
print("  flight_pwm_current.png")
print("  flight_pwm_power.png")

print("\nDone.")