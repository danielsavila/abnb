from load_data import df
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

pd.set_option('display.max_rows', None)

df.columns
information = pd.DataFrame(df.isna().sum())
information.tail()

'''
there is so much missing data here there are some columns that are 
completely unusable. for columns that are missing more than half of their data
i am going to drop.
'''

decision_threshold = round(df.shape[0]/2, 0)

for column in df.columns:
    if df[column].isna().sum() < decision_threshold:
        continue
    else:
        df = df.drop(column, axis = 1)
        
        
# of the data that is left, are individual rows missing lots of the same columns?
df[df["vacant_days"].isna() == True].shape
# turns out all the columns missing vacant_days are also missing all the other columns as well
# by deleing these columns we would be losing ~18% of our data, but since I cannot predict the values
# for these rows, there really isnt much I can do. 

df = df[df["vacant_days"].isna() == False]
# df is left with 27648 rows.

df.shape

# only missing values are in the min_nights_avg, which number 6098.
# how should we handle the missing data problem?
# i could predict the values via ml
# i could use an average?
# i could use an average with some error?

df["min_nights_avg"].mean()
df["min_nights_avg"].describe()

# predicting the values with ml means that i would have to spend a lot of time testing, evaluating models.
# at this time not really worth the effort. might be something worth coming back to.

# in the mean time I will create fake data using the mean and distribution of this column.

# i cant just default to the normal distribution, need to check the distribution of this data
sns.histplot(df["min_nights_avg"])
# seems to be approximately bimodal around ~2 and 30, with few outliers greater than 365
df = df[df["min_nights_avg"] < 365]

# since we have bimodal distrubtion, lets randomly select the mean and add some variance.
arr = np.random.choice([2, 30], size = df[df["min_nights_avg"].isna() == True].shape[0])
variance = np.random.choice([-1, 0, 1], size = arr.shape)
arr = arr + variance

replacement_values = pd.DataFrame({"index": df[df["min_nights_avg"].isna() == True].reset_index()["index"],
                                     "arr": arr})

df = df.reset_index()
df = df.merge(replacement_values, on = "index").drop("arr", axis = 1)

# now we have complete dataframe


# the following tells us that we have 300 unique listings per city
for city in df["city"].unique():
    print(city, len(df[df["city"] == city]["listing_id"].unique()))