import pandas as pd

FILE = "hover_vehicle_local_position_0.csv"

df = pd.read_csv(FILE)

# Timestamp PX4: microsecond -> second
t = (df["timestamp"] - df["timestamp"].iloc[0]) / 1e6

# PX4 local z: z âm khi máy bay bay lên
alt = -df["z"]
vz = df["vz"]

# Điều kiện candidate hover
hover = abs(vz) < 0.15

# Tìm các đoạn liên tục
groups = (hover != hover.shift()).cumsum()

print("\n=== FLIGHT ===")
print(f"Start : {t.iloc[0]:.3f} s")
print(f"End   : {t.iloc[-1]:.3f} s")
print(f"Total : {t.iloc[-1] - t.iloc[0]:.3f} s")

print("\n=== CANDIDATE HOVER ===")

for _, g in df.groupby(groups):
    idx = g.index

    if not hover.loc[idx[0]]:
        continue

    start = t.loc[idx[0]]
    end = t.loc[idx[-1]]
    duration = end - start

    if duration >= 3:
        alt_mean = alt.loc[idx].mean()
        vz_mean = vz.loc[idx].mean()

        print(
            f"{start:8.2f} -> {end:8.2f} s "
            f"| duration = {duration:6.2f} s "
            f"| altitude = {alt_mean:6.2f} m "
            f"| mean vz = {vz_mean:7.3f} m/s"
        )