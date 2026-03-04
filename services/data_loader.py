import pandas as pd

def load_data(filepath):
    df_container = pd.read_excel(filepath, sheet_name="Containers")
    df_position = pd.read_excel(filepath, sheet_name="Positions")
    df_hydro = pd.read_excel(filepath, sheet_name="Hydrostatic")

    # loại bỏ khoảng trắng cột
    df_position.columns = df_position.columns.str.strip()
    df_hydro.columns = df_hydro.columns.str.strip()

    return df_container, df_position, df_hydro