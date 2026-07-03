# Fuzzy Language in Data Science

## Communication is a Two-way Street

"""
Key questions:
- what is the reason behind the request? - surveying, investing, creating?
- what is the right question to ask?

"""

## Fuzzy language

# Customer churn is when a customer ceases to be a customer (e.g. via  unsubscribing)

import pandas as pd
import datetime as dt

data = pd.read_csv("rfm_xmas19.txt", parse_dates=["trans_date"])
group_by_customer = data.groupby("customer_id")
last_transaction = group_by_customer["trans_date"].max()

best_churn=pd.DataFrame(last_transaction)

cutoff_day=dt.datetime(2019,10,16)

best_churn["churned"]=best_churn["trans_date"].apply(lambda date: 1 if date < cutoff_day else 0)

# Aggregate Data by Customer

best_churn["nr_of_transactions"] = group_by_customer.size()

best_churn["amount_spent"]=group_by_customer["tran_amount"].sum()

best_churn=best_churn.drop(columns=["trans_date"])


#  Ranking Customers

## the number of transactions is << amount spent, so normalise the values first.


best_churn["scaled_tran"] = (best_churn["nr_of_transactions"] \
                             - best_churn["nr_of_transactions"].min()) \
                             / (best_churn["nr_of_transactions"].max() \
                             - best_churn["nr_of_transactions"].min())

best_churn["scaled_amount"] = (best_churn["amount_spent"] \
                               -best_churn["amount_spent"].min()) \
                               / (best_churn["amount_spent"].max() \
                               - best_churn["amount_spent"].min())

best_churn["score"] = 100*(.5*best_churn["scaled_tran"] \
                           + .5*best_churn["scaled_amount"])

best_churn = best_churn.sort_values("score", ascending=False)

# Determining a Threshold

"""
Find the mean of the transactions and compute 30% of that. Make this the value of the coupon;

Divide the budget by the value obtained above to get the number of coupons you're going to be sending out;
Pick the first n churned customers where n  is the result of the calculation done in the previous step. This is your cutoff point.
"""

coupon = data["tran_amount"].mean() * 0.3
nr_of_customers = 1000/coupon


# Delivering the Results
top_50_churned = best_churn[best_churn["churned"] == 1][:50]

pd.DataFrame.to_csv(top_50_churned, "best_customers.txt")
