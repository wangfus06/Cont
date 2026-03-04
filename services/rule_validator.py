def validate_scenario(df_result, df_position):
    """
    Kiểm tra:
    1. Không treo container (tier phải liên tục từ 1 -> n)
    2. Không vượt quá MaxTier của position
    3. Position phải tồn tại trong bảng vị trí
    """

    # Kiểm tra position có tồn tại không
    valid_positions = set(df_position["Position"])

    for pos in df_result["Position"].unique():

        if pos not in valid_positions:
            return False, f"Position {pos} không tồn tại trong bảng vị trí"

        stack = df_result[df_result["Position"] == pos].sort_values("Tier")

        tiers = list(stack["Tier"])

        # 1️⃣ Kiểm tra treo (tier phải liên tục)
        for i in range(len(tiers)):
            if tiers[i] != i + 1:
                return False, f"Vi phạm tầng (treo container) tại position {pos}"

        # 2️⃣ Kiểm tra vượt MaxTier
        max_tier_allowed = df_position[
            df_position["Position"] == pos
        ]["MaxTier"].values[0]

        if len(tiers) > max_tier_allowed:
            return False, f"Vượt MaxTier tại position {pos}"

    return True, "Kịch bản hợp lệ"