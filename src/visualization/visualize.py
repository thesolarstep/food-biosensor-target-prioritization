import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os

def generate_plots(df, df_ranked, output_dir="plots"):
    """
    Generates and saves all visualizations for the prioritization framework.
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # 1. Category distribution
    plt.figure(figsize=(8, 5))
    sns.countplot(data=df, x="Category", order=df["Category"].value_counts().index, palette="viridis")
    plt.title("Distribution of Candidate Targets by Category")
    plt.xlabel("Category")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig(f"{output_dir}/category_distribution.png", dpi=300)
    plt.close()

    # 2. Target ranking barplot
    plt.figure(figsize=(10, 8))
    sns.barplot(data=df_ranked, x="Weighted_Total", y="Target_Name", hue="Category", dodge=False, palette="Set2")
    plt.title("Candidate Biosensor Targets Ranked by Overall Score")
    plt.xlabel("Weighted Total Score")
    plt.ylabel("Target Name")
    plt.legend(title="Category")
    plt.tight_layout()
    plt.savefig(f"{output_dir}/target_ranking_barplot.png", dpi=300)
    plt.close()

    # 3. Heatmap of scoring criteria
    plt.figure(figsize=(10, 8))
    heatmap_data = df_ranked.set_index("Target_Name")[["Specificity", "Detectability", "Food_Relevance", "Signal_Generation", "Literature_Support"]]
    sns.heatmap(heatmap_data, annot=True, cmap="YlGnBu", fmt="g")
    plt.title("Heatmap of Scoring Criteria Across Targets")
    plt.tight_layout()
    plt.savefig(f"{output_dir}/heatmap_scoring_criteria.png", dpi=300)
    plt.close()

    # 4. Radar plots for top 10 targets
    top_10 = df_ranked.head(10).reset_index()
    labels = np.array(["Specificity", "Detectability", "Food_Relevance", "Signal_Generation", "Literature_Support"])
    num_vars = len(labels)
    angles = np.linspace(0, 2 * np.pi, num_vars, endpoint=False).tolist()
    angles += angles[:1]

    fig, axes = plt.subplots(2, 5, figsize=(15, 6), subplot_kw=dict(polar=True))
    fig.suptitle("Radar Plots for Top 10 Ranked Candidates", size=16)

    for ax, idx in zip(axes.flatten(), range(min(10, len(top_10)))):
        values = top_10.loc[idx, ["Specificity", "Detectability", "Food_Relevance", "Signal_Generation", "Literature_Support"]].values.flatten().tolist()
        values += values[:1]
        
        ax.plot(angles, values, color='blue', linewidth=2)
        ax.fill(angles, values, color='blue', alpha=0.25)
        ax.set_yticklabels([])
        ax.set_xticks(angles[:-1])
        ax.set_xticklabels(["Spec", "Det", "Food", "Signal", "Lit"], size=8)
        ax.set_title(top_10.loc[idx, "Target_Name"], size=10, pad=10)
        
    plt.tight_layout()
    plt.savefig(f"{output_dir}/radar_plots_top_10.png", dpi=300)
    plt.close()

    # 5. Candidate category comparison
    plt.figure(figsize=(8, 6))
    sns.boxplot(data=df, x="Category", y="Weighted_Total", palette="pastel")
    sns.swarmplot(data=df, x="Category", y="Weighted_Total", color=".25")
    plt.title("Comparison of Weighted Scores by Category")
    plt.xlabel("Category")
    plt.ylabel("Weighted Total Score")
    plt.tight_layout()
    plt.savefig(f"{output_dir}/candidate_category_comparison.png", dpi=300)
    plt.close()
