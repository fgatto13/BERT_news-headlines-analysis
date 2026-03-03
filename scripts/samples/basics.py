# basics.py
# in this file, there are a bunch of useful examples to get started with nltk in Python

import pandas as pd
import matplotlib.pyplot as plt
import nltk 

def plot_data(df):
    # set style for plots
    plt.style.use('ggplot')

    ax = df['event_label']\
    .value_counts()\
    .sort_index()\
    .plot(
        kind='bar', 
        figsize=(10, 6),
        title='Distribution of Event Labels')
    ax.set_xlabel('Event Label')
    ax.set_ylabel('Count')
    plt.show()

def main():
        
    # download the necessary resources for nltk
    nltk.download('averaged_perceptron_tagger_eng', quiet=True)
    nltk.download('maxent_ne_chunker_tab', quiet=True)
    nltk.download('words', quiet=True)

    # read data from our dataset
    df = pd.read_csv('datasets/label-ds.csv')

    # let's take the headline of the 10th news article in our dataset
    example = df['headline'][10]

    # now let's use the nltk library to tokenize the headline
    tokens = nltk.word_tokenize(example)

    # now, let's do some POS for each of these words
    pos_tags = nltk.pos_tag(tokens)

    # let's print the tokens and their POS tags
    for i in range(len(pos_tags)):
        print(pos_tags[i])

    # now we can take these pos tags and put them into entities
    entities = nltk.chunk.ne_chunk(pos_tags)    # takes the recommended named entity chunker to chunk the given list of tagged tokens
    # that basically means that it will group together tokens into chunks of text.
    entities.pprint()    # pretty print the entities

if __name__ == "__main__":
    main()