from wordcloud import WordCloud, STOPWORDS
from collections import Counter
import pandas as pd
import re
import os

# --- Custom word mapping ---
CUSTOM_WORD_MAP = {
    'russia': 'russia',
    'russian': 'russia',
    'ukraine': 'ukraine',
    'ukrainian': 'ukraine',
    'trump': 'trump',
    'biden': 'biden'
}

# --- Extra stopwords ---
EXTRA_STOPWORDS = {
    'said', 'says', 'new', 'one', 'us', 'will', 'also', 'mr', 'ms', 'would', 'could'
}

def clean_and_map_text(text: str) -> str:
    """Lowercase, remove punctuation, map custom words."""
    text = text.lower()
    text = re.sub(r'[^a-z\s]', '', text)
    words = text.split()
    mapped_words = [CUSTOM_WORD_MAP.get(word, word) for word in words]
    return " ".join(mapped_words)

def generate_wordclouds(df: pd.DataFrame, save_dir: str = "docs/assets/wordclouds"):
    """
    Generate one word cloud per outlet per type (total 9) and save as PNG files.
    """
    os.makedirs(save_dir, exist_ok=True)

    outlets = df['outlet'].unique()
    section_order = ['us', 'world', 'opinion','opinions']

    stopwords = set(STOPWORDS).union(EXTRA_STOPWORDS)

    for outlet in outlets:
        outlet_df = df[df['outlet'] == outlet]
        outlet_stopwords = stopwords.union({outlet.lower()})

        for section in section_order:
            section_df = outlet_df[outlet_df['type'] == section]
            if section_df.empty:
                print(f"No headlines for {outlet} — {section}, skipping.")
                continue

            text = " ".join(section_df['headline'].astype(str))
            text = clean_and_map_text(text)

            wc = WordCloud(
                width=800,
                height=400,
                background_color='white',
                stopwords=outlet_stopwords,
                colormap='viridis'
            ).generate(text)

            # Save to PNG
            filename = f"{save_dir}/{outlet}_{section}_wordcloud.png"
            wc.to_file(filename)
            print(f"Saved word cloud: {filename}")

# function to extract the most positive, negative, and neutral headlines for each outlet and section
def extract_extreme_headlines(df: pd.DataFrame):
    results = {}

    for outlet in df['outlet'].unique():
        outlet_df = df[df['outlet'] == outlet]
        results[outlet] = {}

        for section in outlet_df['type'].unique():
            section_df = outlet_df[outlet_df['type'] == section]

            if section_df.empty:
                continue

            most_positive = section_df.loc[
                section_df['roberta_positive'].idxmax()
            ]

            most_negative = section_df.loc[
                section_df['roberta_negative'].idxmax()
            ]

            most_neutral = section_df.loc[
                section_df['roberta_neutral'].idxmax()
            ]

            results[outlet][section] = {
                "most_positive": most_positive['headline'],
                "most_negative": most_negative['headline'],
                "most_neutral": most_neutral['headline']
            }

    return results

# function to extract the top N most common words for each outlet and section
def extract_top_words(df: pd.DataFrame, top_n: int = 5):

    custom_stopwords = set(STOPWORDS).union(EXTRA_STOPWORDS)

    results = {}

    for outlet in df['outlet'].unique():
        outlet_df = df[df['outlet'] == outlet]
        results[outlet] = {}

        for section in outlet_df['type'].unique():
            section_df = outlet_df[outlet_df['type'] == section]

            text = " ".join(section_df['headline'].astype(str))
            text = text.lower()
            text = re.sub(r'[^a-z\s]', '', text)

            words = [
                word for word in text.split()
                if word not in custom_stopwords and len(word) > 2
            ]

            word_counts = Counter(words)
            top_words = word_counts.most_common(top_n)

            results[outlet][section] = top_words

    return results

# --- Usage example ---
if __name__ == "__main__":
    # Load the single final dataset
    df_all = pd.read_csv('datasets/results/bert_results_scores.csv')  # or all_headlines_december.csv

    # Generate 9 word clouds (3 outlets x 3 types)
    # generate_wordclouds(df_all)
    # Extract extreme headlines
    extreme_headlines = extract_extreme_headlines(df_all)
    ex_headlines_df = pd.DataFrame([
        {
            "outlet": outlet,
            "section": section,
            "most_positive": data['most_positive'],
            "most_negative": data['most_negative'],
            "most_neutral": data['most_neutral']
        }
        for outlet, sections in extreme_headlines.items()
        for section, data in sections.items()
    ])
    ex_headlines_df.to_csv('datasets/results/extreme_headlines.csv', index=False)
    # Extract top words
    top_words = extract_top_words(df_all, top_n=5)
    top_words_df = pd.DataFrame([
        {
            "outlet": outlet,
            "section": section,
            "top_words": ", ".join([f"{word} ({count})" for word, count in data])
        }
        for outlet, sections in top_words.items()
        for section, data in sections.items()
    ])
    top_words_df.to_csv('datasets/results/top_words.csv', index=False)

