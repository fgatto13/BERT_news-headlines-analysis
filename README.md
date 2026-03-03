# News Headlines analysis with Python
## Abstract
In the current landscape of news headlines, there is a prevailing tendency to frame news negatively, even when the events reported are positive. This project implements established techniques for sentiment analysis to investigate how leading news media outlets in the United States frame news. For each selected journal, a dataset was compiled from Dec. 1, 2025 to Dec. 31, 2025, including national coverage, international coverage, and opinion pieces.

The core methodology employs a pre-trained RoBERTa-based model for sentiment analysis, which captures contextual nuances in text. 

The results on the news headlines dataset indicate that, while most news outlets generally maintain a neutral framing in their headlines, there is a detectable and consistent presence of negative sentiment, particularly when analyzing coverage of individual events rather than aggregated trends.

When it comes to the actual differences, the results show that from national to opinion pieces, there is an ever growing tendency to present a negative framing of the news or opinion piece, and even though a neutral exposition remains the norm, positive framing is almost non-existent, especially when it comes to opinion pieces.
## Structure
### Project structure
```bash
├──datasets/
│   ├──raw/                 # contains raw data (all articles retrieved for the month of Dec. 2025 for each journal)
│   │   ├──nyt_archive_raw.csv
│   │   ├──wp_archive_raw.csv
│   │   └──wsj_archive_raw.csv
│   ├──results/             # contains the final dataset with sentiment scores attached
│   │   └──bert_results_scores.csv
│   └──all_headlines_december.csv   # cleaned up dataset
├──docs/
│   ├──assets/              # Generated images (charts and word clouds)
│   ├──index.html           # GitHub Pages landing page
│   └──styles.css           # CSS for the documentation pages
└──scripts/
    ├──data_prep/           # contains the script that prepares the dataset (takes the raw datasets and produces a single clean dataset)
    │   └──data_preparation.py
    ├──samples/             # code snippets on the use of NLTK and VADER (not used in the end for context awareness purposes)
    │   ├──basics.py
    │   └──vader_usg.py
    ├──scrapers/            # code used for retrieving data
    │   ├──nyt_api.py       # NYT gives access to dev APIs, so no need to scrape the website
    │   ├──wp_scraper.py    # the WP needed some scraping, but no need for Selenium (static HTML page in return)
    │   └──wsj_scraper.py   # the WSJ needed scraping via Selenium to get all the news in a given time period (2025-12-1 to 2025-12-31)
    ├──plot_functs.py       # collection of functions to plot the results
    ├──roberta_usg.py       # collection of functions to download the model and use it on the dataset
    └──word_cloud_gen.py    # collection of functions to generate word clouds
```
### Notes
- **Documentation & Assets**: Charts and other visual outputs are stored in `docs/assets/`, and `index.html` provides a basic GitHub Pages landing page for the project.
- **Compatibility**: Selenium WebDriver configuration may require OS-specific setup (e.g., ChromeDriver path on Windows).

## Setup
### Python's version
For this project, I'm using `Python 3.13.0`.

Don't forget to create and activate the .venv when cloning this project:
```Bash
# on MacOS
python3 -m venv .venv
source .venv/bin/activate
```
### Modules needed
To check which modules are needed, the file `requirements.txt` lists all of them, though it should be noted that a couple of them are not strictly necessary and were downloaded in the virtual environment in the early stages of development.

In the following command, all *actually used* modules are reported.

To install them, run the following command (assuming you already have **pip** installed)
```Bash
pip install \
pandas \
numpy \
matplotlib \
seaborn \
scipy \
transformers \
torch \
tqdm \
python-dotenv \
wordcloud \
requests \
beautifulsoup4 \
selenium
```
## Covered news media outlets
For this project, the following news media outlets were considered:
- **NYT**: *The New York Times*
- **WP**: *The Washington Post*
- **WSJ**: *The Wall Street Journal*

The reason behind including only three of them is because of the sheer amount of data gathered in the span of just one month between national, international and opinion pieces that amounts to approximately 3.500 headlines between the three news media outlet.

The other reason that these three were chosen is because of their national and international exposure to a vast public, whereas a more niche and conservative media like **Newsmax** or a broadcast media company like **Fox News** do not have what was deemed necessary for this sort of project.

# Results

All visual outputs are stored in `docs/assets/`.

Below are reported all of them in a visual representation for an overall understanding of the results obtained in this project.

## 📊 Sentiment Structure by Outlet

### The New York Times charts
![NYT Sentiment Chart](./docs/assets/charts/nyt_chart.png)

### The Washington Post charts
![WP Sentiment Chart](./docs/assets/charts/wp_chart.png)

### The Wall Street Journal charts 
![WSJ Sentiment Chart](./docs/assets/charts/wsj_chart.png)

## ☁️ Word Clouds by Section

Word clouds are a way to visually represent the most used words in our dataset, excluding stopwords and commonalities (i.e. *Ukraine* and *Ukranian*). These were reported for each journal, for each of the three types of articles that were chosen for this sentiment analysis.

The bigger the word, the most used it is.

---

### The New York Times

**US**

![NYT US Wordcloud](./docs/assets/wordclouds/NYT_us_wordcloud.png)

**World**

![NYT World Wordcloud](./docs/assets/wordclouds/NYT_world_wordcloud.png)

**Opinion**

![NYT Opinion Wordcloud](./docs/assets/wordclouds/NYT_opinion_wordcloud.png)

---

### The Washington Post

**US**

![WP US Wordcloud](./docs/assets/wordclouds/WP_us_wordcloud.png)

**World**

![WP World Wordcloud](./docs/assets/wordclouds/WP_world_wordcloud.png)

**Opinion**

![WP Opinion Wordcloud](./docs/assets/wordclouds/WP_opinions_wordcloud.png)

---

### The Wall Street Journal

**US**

![WSJ US Wordcloud](./docs/assets/wordclouds/WSJ_us_wordcloud.png)

**World**

![WSJ World Wordcloud](./docs/assets/wordclouds/WSJ_world_wordcloud.png)

**Opinion**

![WSJ Opinion Wordcloud](./docs/assets/wordclouds/WSJ_opinion_wordcloud.png)

## Sources
A massive source to make this project possible, other than mentioned outlets' archives, was [this video](https://www.youtube.com/watch?v=QpzMWQvxXWk) from [Rob Mulla](https://www.youtube.com/@robmulla) to understand how to use these models for sentiment analysis.

With that said, code structure and datasets were created by me, based on cited sources.
