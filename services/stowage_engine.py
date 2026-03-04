import random
import pandas as pd

def generate_scenario(df_container, df_position):

    containers = df_container.copy()
    positions = df_position.copy()

    hold_positions = positions[positions["Zone"] == "HOLD"]
    deck_positions = positions[positions["Zone"] == "DECK"]

    stack_map = {}

    for _, row in positions.iterrows():
        stack_map[row["Position"]] = {
            "max_tier": row["MaxTier"],
            "current_tier": 0,
            "Zone": row["Zone"],
            "X": row["X"],
            "Y": row["Y"],
            "Z": row["Z"]
        }

    total_hold_capacity = hold_positions["MaxTier"].sum()

    results = []
    hold_filled_count = 0

    for _, cont in containers.iterrows():

        placed = False

        # RULE: nếu HOLD chưa full → chỉ được xếp HOLD
        if hold_filled_count < total_hold_capacity:
            candidate_positions = hold_positions["Position"].tolist()
        else:
            candidate_positions = positions["Position"].tolist()

        random.shuffle(candidate_positions)

        for pos in candidate_positions:

            if stack_map[pos]["current_tier"] < stack_map[pos]["max_tier"]:

                stack_map[pos]["current_tier"] += 1

                tier = stack_map[pos]["current_tier"]

                results.append({
                    "ContainerID": cont["ContainerID"],
                    "Position": pos,
                    "Zone": stack_map[pos]["Zone"],
                    "Tier": tier,
                    "Weight": cont["Weight"],
                    "X": stack_map[pos]["X"],
                    "Y": stack_map[pos]["Y"],
                    "Z": stack_map[pos]["Z"] + tier * 2,  # giả định mỗi tier cao 2m
                    "KG": cont["KG"]
                })

                if stack_map[pos]["Zone"] == "HOLD":
                    hold_filled_count += 1

                placed = True
                break

        if not placed:
            raise Exception("Không đủ capacity để xếp")

    return pd.DataFrame(results)