import numpy as np
import pandas as pd

#Using lists

# data = [100, 101, 102, 103, 104, 200, 202]

# data = ["Albis", "Pavan", "BC", "Augustine"]

# data = ["Albis", 88 , 'A']

# series = pd.Series(data, index=["a", "b", "c", "d", "e"], name="Pavan", dtype='int64', copy=True)

# series = pd.Series(data, index=["a", "b", "c", "d", "e", "f", "g"])

# series.loc["a"] = 99 #updating values

# print(series.loc["a"]) #Loc property

# print(series.iloc[1]) #using integer position using iloc property

#Filtering by values

# print(series[series < 200])

# print(series)

#Using dictionaries

calories = {"Day 1": 1750, "Day 2": 2100, "Day 3": 1700}

series = pd.Series(calories)

series.loc["Day 2"] += 500

print(series)

series = series[series < 2000]

# print(series.loc["Day 2"])

print(series)