import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# ----------------------------
# Helper: melt sentiment for plotting
# ----------------------------
def melt_sentiment(df: pd.DataFrame, id_vars: list[str], sentiment_cols: list[str] = []) -> pd.DataFrame:
    if sentiment_cols is None:
        sentiment_cols = ['roberta_negative', 'roberta_neutral', 'roberta_positive']

    melted = df.melt(
        id_vars=id_vars,
        value_vars=sentiment_cols,
        var_name='sentiment',
        value_name='score'
    )

    # Clean sentiment labels
    melted['sentiment'] = melted['sentiment'].str.replace('roberta_', '', regex=False).str.capitalize()
    return melted

# ----------------------------
# Map type to human-friendly section names
# ----------------------------
SECTION_MAP = {
    'us': 'National',
    'world': 'International',
    'opinion': 'Op-Ed',
    'opinions': 'Op-Ed'
}

# ----------------------------
# Plot horizontal subplots per outlet
# ----------------------------
def plot_sentiment_by_outlet_sections(df: pd.DataFrame, max_width: float = 15):
    """
    Plots horizontal subplots for each outlet,
    comparing sentiment across us/world/opinion sections.
    """
    outlets = df['outlet'].unique()
    sentiment_cols = ['roberta_negative', 'roberta_neutral', 'roberta_positive']
    sentiment_labels = ['Negative', 'Neutral', 'Positive']
    sentiment_colors = ['red', 'blue', 'green']

    for outlet in outlets:
        outlet_df = df[df['outlet'] == outlet]

        # Compute average sentiment per section
        avg_type = (
            outlet_df.groupby('type')[sentiment_cols]
            .mean()
            .reset_index()
        )

        # Map section names for plotting
        avg_type['section'] = avg_type['type'].map(SECTION_MAP)
        avg_type = avg_type.dropna(subset=['section'])  # remove any unexpected types
        avg_type = avg_type.set_index('section').reindex(['National', 'International', 'Op-Ed']).reset_index()

        # Create horizontal subplots
        fig, axes = plt.subplots(
            nrows=1,
            ncols=3,
            figsize=(max_width, 5),
            sharey=True
        )

        for ax, (_, row) in zip(axes, avg_type.iterrows()):
            values = row[sentiment_cols].values
            ax.barh(sentiment_labels, values, color=sentiment_colors)
            ax.set_xlim(0, 1)
            ax.set_title(row['section'])
            ax.grid(axis='x', linestyle='--', alpha=0.4)

        fig.suptitle(f'Sentiment Structure by Section — {outlet}', fontsize=14)
        plt.tight_layout()
        plt.show()

# ----------------------------
# Example usage
# ----------------------------
if __name__ == "__main__":
    df = pd.read_csv('datasets/results/bert_results_scores.csv')
    plot_sentiment_by_outlet_sections(df)
