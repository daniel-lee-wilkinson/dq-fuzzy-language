# Business Metrics

"""
revenue, average order value (retail), churn rate (subscription-based products), GDP, inflation, unemployment rate

# metrics are observed across time

# --------- What is a good metric ---------?
- accurate
- simple and intelligible
- easy to drill down into
- actionable
- dynamic
- standardised
- business oriented


"""

# --------- Net Promoter Score (NPS) ---------

# - customer success metric, quantifies customer satisfaction.
# Anything from 0 through 6 are called detractors;
# 7 or 8 are called passives;
# 9 or 10 are called promoters;
# NPS = % promoters - % detractors, range from -100% (everyone is a detractor) to 100% (everyone is a promoter)

test_scores = [8, 10, 9, 5, 7, 2, 3, 1]

def categorize(score):
    """Returns NPS category"""
    if score in range(7):
        return "Detractor"
    elif score in (7, 8):
        return "Passive"
    elif score in (9,10):
        return "Promoter"
    return None

categories = [categorize(score) for score in test_scores]


# Net Promoter Score

import pandas as pd
df = pd.read_csv("nps.csv", parse_dates=["event_date"])

year=df["event_date"].dt.year
month=df["event_date"].dt.month
df["yearmonth"] = 100 * year + month

df["category"]=df["score"].apply(categorize)

nps=df.pivot_table(index="yearmonth", columns="category", aggfunc="size", fill_value=0)

nps["total_responses"]=nps.sum(axis="columns")
nps["nps"] = (nps["Promoter"]-nps["Detractor"])/nps["total_responses"]
nps["nps"] = (100*nps["nps"]).astype(int)


# Customer Churn

## when a customer stops being a customer, they have churned
## churn_rate = nr_churned_customers/nr_total_customers

import pandas as pd
import matplotlib.pyplot as plt

subs = pd.read_csv("muscle_labs.csv",parse_dates=["end_date","start_date"])
subs["churn_month"]=subs["end_date"].dt.year*100 + subs["end_date"].dt.month
monthly_churn = pd.DataFrame({"total_churned": subs.groupby("churn_month").size()})


# Date Wrangling

# monthly_churn until now only contains months in which there IS churn. We need to add the other months back.

years = list(range(2011,2015))
months = list(range(1,13))
yearmonths = [y*100+m for y in years for m in months]
yearmonths = yearmonths[:-1]

churn = pd.DataFrame({"yearmonth": yearmonths})

churn=pd.merge(churn, monthly_churn, how="left", left_on="yearmonth", right_index=True)
churn['total_churned'] = churn['total_churned'].fillna(0).astype(int)


# Churn Rate
## churn_rate = nr_churned_customers/nr_total_customers
## nr_total_customers is defined as the number of customers at the beginning of the time period (month)

import datetime as dt

arange = __import__("numpy").arange


# Ellipse = __import__("matplotlib").patches.Ellipse
# ax = churn.plot(x="yearmonth", y="churn_rate", figsize=(12,6), rot=45, marker=".")
# start, end = ax.get_xlim()
# xticks = yearmonths[2::3]
# ax.set_xticks(range(2, len(yearmonths), 3))
# ax.set_xticklabels(xticks)
# circle = Ellipse((35, churn.loc[churn.yearmonth == "201312", "churn_rate"].iloc[0]),
#                  5, 0.065, color='sandybrown', fill=False
#                    )
# ax.add_artist(circle)
# ax.xaxis.label.set_visible(False)
# ax.spines['top'].set_visible(False)
# ax.spines['right'].set_visible(False)
# ax.get_legend().remove()
# plt.show()


def get_customers(yearmonth):
    year = yearmonth // 100
    month = yearmonth - year * 100
    date = dt.datetime(year, month, 1)
    prev_month = dt.datetime(year, month, 1) - dt.timedelta(days=1)
    prev_month = dt.datetime(prev_month.year, prev_month.month, 1)

    return ((subs["start_date"] < date) & (prev_month <= subs["end_date"])).sum()


churn["total_customers"] = churn["yearmonth"].apply(get_customers)
churn["churn_rate"] = churn["total_churned"] / churn["total_customers"]
churn["yearmonth"] = churn["yearmonth"].astype(str)

arange = __import__("numpy").arange
Ellipse = __import__("matplotlib").patches.Ellipse
ax = churn.plot(x="yearmonth", y="churn_rate", figsize=(12, 6), rot=45, marker=".")
start, end = ax.get_xlim()
xticks = yearmonths[2::3]
ax.set_xticks(range(2, len(yearmonths), 3))
ax.set_xticklabels(xticks)
circle = Ellipse((35, churn.loc[churn.yearmonth == "201312", "churn_rate"].iloc[0]),
                 5, 0.065, color='sandybrown', fill=False
                 )
ax.add_artist(circle)
ax.xaxis.label.set_visible(False)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.get_legend().remove()
plt.show()

