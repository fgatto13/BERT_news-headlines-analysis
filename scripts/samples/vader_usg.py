# Here we will focus on using VADER (Valence Aware Dictionary and sEntiment Reasoner) for sentiment analysis
# VADER is specifically attuned to sentiments expressed in social media, and works well on texts from other domains
# It is available in the NLTK library
# Uses a "Bag of Words" approach, which means that it looks at each word in the text
# 
# and assigns a sentiment score to it based on a predefined lexicon
# - stop words are removed (e.g., "is", "the", "and")
# - each word is scored and combined to a total score
# for each word, VADER gives us a score for how positive, negative, neutral, and compound it is
#
# Note that it does not detect relationships between words, so it may not capture the full context of a sentence

from nltk.sentiment import SentimentIntensityAnalyzer
from tqdm import tqdm
import pandas as pd
import nltk 
import os

# function to download required nltk resources. Always needed before using nltk functionalities from this file
def download_required_resources():
    # download the necessary resources for nltk
    nltk.download('averaged_perceptron_tagger_eng', quiet=True)
    nltk.download('maxent_ne_chunker_tab', quiet=True)
    nltk.download('words', quiet=True)
    nltk.download('vader_lexicon', quiet=True)

# function to show some example usage of the SentimentIntensityAnalyzer
# takes a SentimentIntensityAnalyzer object as input and prints the polarity scores for some example sentences
def example_vader_usage(sia: SentimentIntensityAnalyzer):
    # let's see some example sentiment scores
    # with the polarity_scores method, 
    # you'll see a neutral score, a negative score, a positive score, and a compound score, 
    # all in float format, either positive or negative
    print(sia.polarity_scores("This is a great movie!"))  # example usage
    print(sia.polarity_scores("This is a terrible movie!"))
    print(sia.polarity_scores("The movie was okay, not great but not terrible."))

# function to create a dataframe from the sentiment analysis results
# takes a dictionary of results as input and returns a pandas DataFrame (or None if there was an error)
def create_dataframe_from_results(res) -> pd.DataFrame | None:
    try:
        # let's apply the polarity_scores method to the headline column of our dataset
        res = {} # dictionary to store the results
        for i ,row in tqdm(df.iterrows(), total=len(df)):
            text = row['headline']
            myid = row['id']
            res[myid] = sia.polarity_scores(text)
        
        # creates a transposed the dataframe
        vaders = pd.DataFrame.from_dict(res).T 
        # reset index and rename the index column to 'id'
        vaders = vaders.reset_index().rename(columns={'index':'id'})    
        # merge the vaders dataframe with the original dataframe on 'id'
        vaders = vaders.merge(df, how='left')

        return vaders
    except Exception as e:
        print(f"Error creating DataFrame: {e}")
        return None

if __name__ == "__main__":
    download_required_resources()

    # create a sentiment intensity analyzer object
    sia = SentimentIntensityAnalyzer()

    # now let's apply this to our dataset
    df = pd.read_csv('datasets/headlines.csv')
    df.columns = df.columns.str.strip()
    vaders = create_dataframe_from_results(df)
    if vaders is not None:
        # now let's save the results to a csv file
        if not os.path.exists('results'):
            os.makedirs('results')
        vaders.to_csv('results/vader_sentiment_scores.csv', index=False)
    else:
        print("Failed to create sentiment scores DataFrame.")