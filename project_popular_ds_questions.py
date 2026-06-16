# Guided Project: Popular Data Science Questions

"""
# Stack Exchange

## Kinds of questions welcome on Data Science Stack Exchange
- theoretical questions
- programming issues for DS projects

# Subdivision of Site
- questions
- tags
- users
- unanswered

For both questions and answers:
- The posts's score;
- The posts's title;
- The posts's author;
- The posts's body;
For questions only:
- How many users have it on their "
- The last time the question as active;
- How many times the question was viewed;
- Related questions;
- The question's tags;

# Potential relevant table names

- Posts
- PostTags
- Tags
- TagSynonyms


SELECT Id, CreationDate,
       Score, ViewCount, Tags,
       AnswerCount, FavoriteCount
  FROM Posts
 WHERE PostTypeId = 1 AND YEAR(CreationDate) = 2019;

"""

# Getting the data

