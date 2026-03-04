import numpy as np

def interpolate_km(displacement, df_hydro):
    """
    Nội suy tuyến tính KM theo displacement
    """
    x = df_hydro["Displacement"].values
    y = df_hydro["KM"].values

    return np.interp(displacement, x, y)


def calculate_stability(df_scenario, df_hydro, lightweight=8000):
    """
    lightweight: trọng lượng tàu rỗng (có thể fix hoặc đọc từ file)
    """

    cargo_weight = df_scenario["Weight"].sum()

    displacement = lightweight + cargo_weight

    # KG = VCG tổng
    kg = (df_scenario["Weight"] * df_scenario["Z"]).sum() / cargo_weight

    km = interpolate_km(displacement, df_hydro)

    gm = km - kg

    return {
        "CargoWeight": cargo_weight,
        "Displacement": displacement,
        "KG": round(kg, 3),
        "KM": round(km, 3),
        "GM": round(gm, 3)
    }