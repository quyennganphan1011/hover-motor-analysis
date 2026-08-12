import pandas as pd

FILE = "hover_vehicle_local_position_0.csv"

df = pd.read_csv(FILE)

# Timestamp: microsecond -> second
t = (df["timestamp"] - df["timestamp"].iloc[0]) / 1e6

# PX4 local z -> altitude
alt = -df["z"]
vz = df["vz"]

# Candidate hover
hover = abs(vz) < 0.15

# Các đoạn liên tục
groups = (hover != hover.shift()).cumsum()

print("\n=== HOVER CANDIDATES + ALTITUDE STABILITY ===")

for _, g in df.groupby(groups):

    idx = g.index

    if not hover.loc[idx[0]]:
        continue

    start = t.loc[idx[0]]
    end = t.loc[idx[-1]]
    duration = end - start

    # Bỏ đoạn quá ngắn
    if duration < 5:
        continue

    alt_seg = alt.loc[idx]
    vz_seg = vz.loc[idx]

    print(
        f"{start:8.2f} -> {end:8.2f} s"
        f" | {duration:6.2f} s"
        f" | alt mean={alt_seg.mean():6.2f} m"
        f" | alt std={alt_seg.std():6.3f} m"
        f" | alt range={alt_seg.max()-alt_seg.min():6.3f} m"
        f" | vz mean={vz_seg.mean():7.3f}"
    )