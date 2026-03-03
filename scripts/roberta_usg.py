# a RoBERTa-based model can pick up on more complex linguistic features and relationships between words, 
# which can lead to more accurate sentiment analysis.
# It can understand context better than VADER, as do other transformer-based models.
from transformers import AutoTokenizer, AutoModelForSequenceClassification
from scipy.special import softmax
from dotenv import load_dotenv
from tqdm import tqdm
import pandas as pd
import os

def get_model(model_name: str = "cardiffnlp/twitter-roberta-base-sentiment-latest"):
    """
    Load the RoBERTa tokenizer and model.
    Optionally use Hugging Face access token from .env.
    """
    load_dotenv()
    access_token = os.getenv("HF_TOKEN", None)
    
    tokenizer = AutoTokenizer.from_pretrained(model_name, token=access_token)
    model = AutoModelForSequenceClassification.from_pretrained(model_name, token=access_token)
    return tokenizer, model

def polarity_scores_roberta(text: str, tokenizer, model) -> dict:
    """
    Compute sentiment probabilities for a single text using RoBERTa.
    Returns a dictionary with negative, neutral, positive scores.
    """
    encoded_text = tokenizer(text, return_tensors='pt')
    output = model(**encoded_text)
    logits = output.logits[0].detach().numpy()
    probs = softmax(logits)
    return {
        'roberta_negative': probs[0],
        'roberta_neutral': probs[1],
        'roberta_positive': probs[2]
    }

def add_roberta_scores(df: pd.DataFrame, tokenizer, model) -> pd.DataFrame:
    """
    Add RoBERTa sentiment scores to a dataframe with a 'headline' column.
    """
    results = {}
    for _, row in tqdm(df.iterrows(), total=len(df)):
        text = row['headline']
        row_id = row['Id']
        results[row_id] = polarity_scores_roberta(text, tokenizer, model)
    
    scores_df = pd.DataFrame.from_dict(results, orient='index').reset_index().rename(columns={'index':'Id'})
    return df.merge(scores_df, on='Id', how='left')

if __name__ == "__main__":
    tokenizer, model = get_model()
    
    raw_path = f"datasets/all_headlines_december.csv"
    
    if not os.path.exists(raw_path):
        raise FileNotFoundError(f"No file found at {raw_path}")
    
    df = pd.read_csv(raw_path)
    df.columns = df.columns.str.strip()
    
    # compute sentiment scores
    scored_df = add_roberta_scores(df, tokenizer, model)
    
    output_path = f'datasets/results/bert_results_scores.csv'
    scored_df.to_csv(output_path, index=False)
    print(f"Saved scored dataset to {output_path}")
