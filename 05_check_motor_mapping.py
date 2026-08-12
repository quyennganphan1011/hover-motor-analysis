import pandas as pd

ESC_FILE = "hover_esc_status_0.csv"
ACT_FILE = "hover_actuator_outputs_1.csv"


# ============================================================
# READ FILES
# ============================================================

esc = pd.read_csv(ESC_FILE)
act = pd.read_csv(ACT_FILE)


# ============================================================
# CHECK ESC MAPPING
# ============================================================

print("\n" + "=" * 70)
print("ESC MAPPING")
print("=" * 70)

for i in range(4):

    address_col = f"esc[{i}].esc_address"
    function_col = f"esc[{i}].actuator_function"

    addresses = esc[address_col].dropna().unique()
    functions = esc[function_col].dropna().unique()

    print(f"\nESC index {i}")
    print(f"  ESC address      : {addresses}")
    print(f"  actuator_function: {functions}")


# ============================================================
# CHECK ACTUATOR OUTPUT
# ============================================================

print("\n" + "=" * 70)
print("ACTUATOR OUTPUT")
print("=" * 70)

for i in range(4):

    col = f"output[{i}]"

    print(f"\nActuator output[{i}]")

    print(f"  min  : {act[col].min():.1f}")
    print(f"  max  : {act[col].max():.1f}")
    print(f"  mean : {act[col].mean():.1f}")


# ============================================================
# UNIQUE ESC FUNCTION VALUES
# ============================================================

print("\n" + "=" * 70)
print("ACTUATOR FUNCTION VALUES")
print("=" * 70)

for i in range(4):

    col = f"esc[{i}].actuator_function"

    values = (
        esc[col]
        .value_counts()
        .sort_index()
    )

    print(f"\nESC[{i}]")
    print(values.to_string())


print("\nDone.")