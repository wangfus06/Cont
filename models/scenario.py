def validate_scenario(df, df_position):

    # 1. Check floating
    for pos in df["Position"].unique():
        stack = df[df["Position"] == pos].sort_values("Tier")
        tiers = list(stack["Tier"])

        for i in range(len(tiers)):
            if tiers[i] != i + 1:
                return False, f"Container treo tại {pos}"

    # 2. Check MaxTier
    for pos in df["Position"].unique():
        max_tier = df_position[df_position["Position"] == pos]["MaxTier"].values[0]
        if df[df["Position"] == pos]["Tier"].max() > max_tier:
            return False, f"Vượt MaxTier tại {pos}"

    # 3. HOLD full rule
    hold_positions = df_position[df_position["Zone"] == "HOLD"]["Position"].tolist()
    hold_capacity = df_position[df_position["Zone"] == "HOLD"]["MaxTier"].sum()

    hold_count = df[df["Position"].isin(hold_positions)].shape[0]

    if hold_count < hold_capacity:
        if any(df["Zone"] == "DECK"):
            return False, "Xếp DECK khi HOLD chưa full"

    return True, "Scenario hợp lệ"