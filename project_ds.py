
import pandas as pd
import re
import matplotlib.pyplot as plt

"""
Project goal: 

- compare most tagged and most viewed tags in 2019 dataset
- determine the share of all questions whose tags relate to deep learning

Data sources: 

Stack Exchange Data Science questions, overview at https://datascience.stackexchange.com/

Datasets:

1. "2019_questions.csv"
2. "all_questions.csv" (includes entries from 2018 and 2019)

Method:

- get overview of the raw datasets (head, shape, dtypes, null counts)
- clean up the datasets, parse the tag lists
- counts of each tag, of both viewed and used tags
- compare the viewed vs used tags
- identify share of deep learning related tags and artificial intelligence related tags

"""



print("------------READ IN AND EXPLORE DATA------------")


# Helper function
def read_and_explore_csv(csv_path):
    """

    :param csv_path:
    """
    df = pd.read_csv(csv_path)
    print("------------csv saved as a pandas dataframe------------")
    print("------------initial data exploration------------")
    print(f"df has the shape: {df.shape}\n")
    print(f"df has the following header: \n {df.head()}\n")
    print(f"df has the following data types: \n {df.dtypes}\n")
    print(f"df contains the following number of NULLs per variable: \n {df.isnull().sum()}")
    return df


popular_posts = pd.read_csv("2019_questions.csv", parse_dates=["CreationDate"])

print(f"File was read in with shape {popular_posts.shape} and head:\n "
      f"{popular_posts.head()}.\n It contains the following number of NULLs per variable:\n"
      f" {popular_posts.isnull().sum()} and has the following data types:\n"
      f" {popular_posts.dtypes}")



print("------------CLEAN UP DATASET------------")
# There are nulls in FavoriteCount. Count them, convert them.
popular_posts["FavoriteCount"]=popular_posts["FavoriteCount"].fillna(0).astype(int)
# check data types again

print(f"popular_posts has the following data types:\n {popular_posts.dtypes}")

# clean up the Tags
def clean_tags(tag_list):
    """
    :param tag_list:
    :return: split tag list
    """
    if not isinstance(tag_list, list):
        return tag_list
    return [re.sub(r'^<|>$', '', tag) for tag in tag_list]

popular_posts["Tags"]=popular_posts["Tags"].str.split("><")

popular_posts["Tags"]=popular_posts["Tags"].apply(clean_tags)
print(f"The cleaned up popular_posts has the following header: \n {popular_posts.head()}")

# Count the number of times each tag is used

tag_count_dict = {}

for tags in popular_posts['Tags']:
    for tag in tags:
        if tag in tag_count_dict:
            tag_count_dict[tag] +=1
        else:
            tag_count_dict[tag] = 1

			
# convert the tag count dictionary to a dataframe

tags_count_df = pd.DataFrame.from_dict(tag_count_dict, orient="index", columns=["Count"])
tags_count_df.rename(columns={0: "Count"}, inplace=True)
# preview the tags_df
print(tags_count_df.head())
# create object of most tagged
most_tagged = tags_count_df.sort_values("Count", ascending=False).head(20)

most_tagged.head(20).plot(kind="barh", figsize=(16,8), title="Most Tagged")

print(popular_posts.columns)

# initiate a dictionary for the number of views each tag has

tag_view_count = {}

# iterate to populate dictionary
for index, row in popular_posts.iterrows():
    tags = row['Tags']
    views = row['ViewCount']
    for tag in tags:
        if tag in tag_view_count:
            tag_view_count[tag] += views
        else:
            tag_view_count[tag] = views

most_viewed_tags = pd.DataFrame.from_dict(tag_view_count, orient="index", columns=["ViewCount"])
top_20_viewed_tags = most_viewed_tags.sort_values(by ="ViewCount", ascending=False).head(20)
top_20_viewed_tags.plot(kind="barh", figsize=(16, 8), title="Most Viewed Tags") # plot 20 most viewed tags

# comparing most tagged and most viewed
in_most_tagged = pd.merge(most_tagged, most_viewed_tags, how="left", left_index=True, right_index=True)

in_most_viewed = pd.merge(most_tagged, most_viewed_tags, how="right", left_index=True, right_index=True)

print(f"The number of most-viewed apps is {len(in_most_viewed)} and the number of most-tagged is {len(in_most_tagged)}."
      f" Many tags are synonyms of each other. This is explored below in the deep learning section.\n")


# ------ Analyse all questions dataset -------
print("------------READ IN AND PREVIEW ALL QUESTIONS DATASET------------")
all_questions = read_and_explore_csv("all_questions.csv")


print("------------CLEAN ALL QUESTIONS DATASET------------")

all_questions['Tags'] = (all_questions['Tags'].str.strip('<>').str.split('><'))

print(all_questions.head())

question_tag_count= dict()

for tags in all_questions["Tags"]:
    for tag in tags:
        if tag in question_tag_count:
            question_tag_count[tag] += 1
        else:
            question_tag_count[tag] = 1

question_tag_count = pd.Series(question_tag_count)
print(f"There are {len(question_tag_count)} unique tags") # 559 unique tags

question_tag_count = question_tag_count.sort_values(ascending=False)
print(f"The head of the count of tags is as follows: \n{question_tag_count.head()}")

print("------------QUESTION: What percentage of tags are deep learning related?------------")

print("DEFINE DEEP LEARNING TAGS")

# function
def deep_learning(tag):
    """
    Synonyms for deep-learning are manually defined based on a review of the StackExchange website
    :param tag:
    :return:
    """
    deep_learning_tags = ["lstm", "cnn", "scikit-learn", "tensorflow",
                          "keras", "neural-network", "deep-learning", "deep-network",
                          "clustering", "classification"]
    for tag in tags:
        if tag in deep_learning_tags:
            return 1
    return 0

all_questions['DeepLearning'] = all_questions['Tags'].apply(deep_learning)
print(f"The deep learning value counts in all_questions are : \n{all_questions['DeepLearning'].value_counts()}")

# What percentage of all tags related to deep learning?
deep_learning_tags = ["lstm", "cnn", "scikit-learn", "tensorflow",
                      "keras", "neural-network", "deep-learning","deep-network",
                      "clustering","classification"]
deep_learning_tag_counts = question_tag_count[question_tag_count.index.isin(deep_learning_tags)].sum()
total_tag_counts = question_tag_count.sum()
percent_deep_learning = (deep_learning_tag_counts / total_tag_counts) * 100
print(f"Percentage of deep learning related tags: {percent_deep_learning:.2f}%") # 22.6%


def artificial_intelligence(tag):
    """
    Synonyms for artificial intelligence are manually defined based on a review of the StackExchange website
    :param tag:
    :return:
    """
    artificial_intelligence_tags = ["ai","artificial-intelligence","naive-bayes-classifier",
                                    "naive-bayes-algorithm", "openai-gpt","pretraining",
                                    "orange","cnn", "image-classification", "pytorch"]
    for tag in tags:
        if tag in artificial_intelligence_tags:
            return 1
    return 0


all_questions['ArtificialIntelligence'] = all_questions['Tags'].apply(artificial_intelligence)
print(f"The artificial intelligence tag value counts in all_questions are : \n{all_questions['ArtificialIntelligence'].value_counts()}")

# What percentage of all tags related to deep learning?
artificial_intelligence_tags = ["ai", "artificial-intelligence", "naive-bayes-classifier",
                                "naive-bayes-algorithm", "openai-gpt", "pretraining",
                                "orange", "cnn", "image-classification", "pytorch"]
artificial_intelligence_tags_counts = question_tag_count[question_tag_count.index.isin(artificial_intelligence_tags)].sum()
total_tag_counts = question_tag_count.sum()
percent_artificial_intelligence = (artificial_intelligence_tags_counts / total_tag_counts) * 100
print(f"Percentage of artificial intelligence related tags: {percent_artificial_intelligence:.2f}%") # 2.94%



"""
Outcomes:

- 22.6% of tags in the all questions dataset are deep learning-related
- 2.97% of tags in the all questions dataset are artificial-intelligence related

Next steps:
- compare the share of AI-related tags post 2019 (Chatgpt and consumer use of AI chatbots took off around 2022)

"""