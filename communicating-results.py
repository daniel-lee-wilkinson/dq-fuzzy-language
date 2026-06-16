# Communicating Results

## The scenario

import pandas as pd

playstore = pd.read_csv("googleplaystore.csv")
print(playstore.shape)


answer="no" # We don't care about free apps for this project

playstore.drop(labels=10472, inplace=True)


## Cleaning the data

def clean_size(size):
    """Convert file size string to float and megabytes"""
    size = size.replace("M","")
    if size.endswith("k"):
        size = float(size[:-1])/1000
    elif size == "Varies with device":
        size = np.nan
    else:
        size = float(size)
    return size



paid.drop("Type", axis="columns", inplace=True)
paid["Reviews"] = paid["Reviews"].astype(int)
paid["Size"] = paid["Size"].apply(clean_size).astype(float)
paid.info()


# Removing Duplicates
paid.sort_values("Reviews", ascending=False, inplace=True)

paid.drop_duplicates("App", inplace=True)
print(paid.duplicated("App").sum())
paid.reset_index(inplace=True, drop=True)


# Exploring the Price

