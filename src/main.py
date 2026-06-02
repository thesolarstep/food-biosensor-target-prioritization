from database_mining.mining import get_data_sources, save_sources_catalog
from target_extraction.extraction import get_candidate_targets, save_candidate_targets
from scoring.scorer import load_scoring_weights, apply_scoring, save_scoring_results
from ranking.ranker import rank_targets, save_ranked_targets
from visualization.visualize import generate_plots
import os

def main():
    print("Starting Biosensor Target Prioritization Pipeline...")

    # 1. Database Mining
    print("Step 1: Mining data sources...")
    sources = get_data_sources()
    save_sources_catalog(sources)

    # 2. Target Extraction
    print("Step 2: Extracting candidate targets...")
    targets = get_candidate_targets()
    df = save_candidate_targets(targets)

    # 3. Scoring
    print("Step 3: Applying scoring framework...")
    weights = load_scoring_weights()
    df, df_scoring = apply_scoring(df, weights)
    save_scoring_results(df_scoring)

    # 4. Ranking
    print("Step 4: Ranking candidates...")
    df_ranked = rank_targets(df)
    save_ranked_targets(df_ranked)

    # 5. Visualization
    print("Step 5: Generating visualizations...")
    generate_plots(df, df_ranked)

    print("\nPipeline execution complete.")
    print("Outputs generated:")
    print("- sources_catalog.csv")
    print("- candidate_targets.csv")
    print("- target_profiles.csv")
    print("- target_scoring.csv")
    print("- ranked_targets.csv")
    print("- plots/ (directory containing visualization PNGs)")
    print("\nNote: Generated files are listed in .gitignore and should not be committed.")

if __name__ == "__main__":
    main()
