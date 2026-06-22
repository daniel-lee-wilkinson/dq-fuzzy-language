
import pandas as pd
import re
import matplotlib.pyplot as plt

print("------------READ IN AND EXPLORE DATA------------")
popular_posts=pd.read_csv("2019_questions.csv", parse_dates=["CreationDate"])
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



# ------ Analyse all questions dataset -------
print("------------READ IN AND PREVIEW ALL QUESTIONS DATASET------------")
all_questions = pd.read_csv("all_questions.csv")
print(all_questions.head())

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
print(question_tag_count.head())

print("------------QUESTION: What percentage of tags are deep learning related?------------")

print("DEFINE DEEP LEARNING TAGS")

def deep_learning(tag):
    """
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
print(all_questions['DeepLearning'].value_counts())

# What percentage of all tags related to deep learning?

deep_learning_tags = ["lstm", "cnn", "scikit-learn", "tensorflow",
                      "keras", "neural-network", "deep-learning","deep-network",
                      "clustering","classification"]
deep_learning_tag_counts = question_tag_count[question_tag_count.index.isin(deep_learning_tags)].sum()
total_tag_counts = question_tag_count.sum()
percent_deep_learning = (deep_learning_tag_counts / total_tag_counts) * 100
print(f"Percentage of deep learning related tags: {percent_deep_learning:.2f}%") # 22.6%
