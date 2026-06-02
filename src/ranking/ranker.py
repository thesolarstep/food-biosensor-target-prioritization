import pandas as pd

def rank_targets(df):
    """
    Sorts and ranks the candidate targets based on their weighted total scores.
    """
    df_ranked = df.sort_values(by="Weighted_Total", ascending=False)
    return df_ranked

def save_ranked_targets(df_ranked, output_path="ranked_targets.csv"):
    df_ranked[["Target_ID", "Target_Name", "Category", "Weighted_Total"]].to_csv(output_path, index=False)
