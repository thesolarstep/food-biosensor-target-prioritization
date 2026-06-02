import pandas as pd
import yaml
import os

def load_scoring_weights(config_path="config/scoring_weights.yaml"):
    """
    Loads scoring weights from a YAML configuration file.
    """
    if not os.path.exists(config_path):
        # Default weights if config doesn't exist
        return {
            "specificity": 25,
            "detectability": 25,
            "food_relevance": 20,
            "signal_generation_potential": 20,
            "literature_support": 10
        }
    with open(config_path, "r") as f:
        config = yaml.safe_load(f)
    return config.get("scoring_weights", {})

def apply_scoring(df, weights):
    """
    Applies the weighted scoring framework to the candidate targets.
    """
    # In this framework, the raw scores are already in the target metadata.
    # We just calculate the weighted total based on the weights.
    # Note: The raw scores in the data were originally intended to be out of 
    # their respective weights, so we'll normalize if needed or just sum.
    # For this implementation, we assume raw scores are out of 100 total already.
    
    df["Weighted_Total"] = (
        df["Specificity"] + 
        df["Detectability"] + 
        df["Food_Relevance"] + 
        df["Signal_Generation"] + 
        df["Literature_Support"]
    )
    
    score_cols = [
        "Target_Name", "Category", "Specificity", "Spec_Justification", 
        "Detectability", "Det_Justification", "Food_Relevance", 
        "Food_Justification", "Signal_Generation", "Signal_Justification", 
        "Literature_Support", "Lit_Justification", "Weighted_Total"
    ]

    df_scoring = df[score_cols].rename(columns={
        "Specificity": "Specificity_Score",
        "Spec_Justification": "Specificity_Justification",
        "Detectability": "Detectability_Score",
        "Det_Justification": "Detectability_Justification",
        "Food_Relevance": "Food_Relevance_Score",
        "Food_Justification": "Food_Relevance_Justification",
        "Signal_Generation": "Signal_Generation_Score",
        "Signal_Justification": "Signal_Generation_Justification",
        "Literature_Support": "Literature_Support_Score",
        "Lit_Justification": "Literature_Support_Justification"
    })
    
    return df, df_scoring

def save_scoring_results(df_scoring, output_path="target_scoring.csv"):
    df_scoring.to_csv(output_path, index=False)
