import numpy as np
import pandas as pd
from time import time
from IPython.display import display

import matplotlib
import seaborn as sns

import matplotlib.pyplot as plt
# %matplotlib inline
import visuals as vs


data = pd.read_csv("data/winequality-red.csv", sep=';')

n_wines = data.shape[0]

quality_above_6 = data.loc[data['quality'] > 6]
n_above_6 = quality_above_6.shape[0]

quality_below_5 = data.loc[data['quality'] < 5]
n_below_5 = quality_below_5.shape[0]

quality_between_5 = data.loc[(data['quality'] >= 5) & (data['quality'] <= 6)]
n_between_5 = quality_between_5.shape[0]

greater_percent = n_above_6*100.0/n_wines

print("Total number of wine data: {}".format(n_wines))
print("Wines with rating 7 and above: {}".format(n_above_6))
print("Wines with rating less than 5: {}".format(n_below_5))
print("Wines with rating 5 and 6: {}".format(n_between_5))
print("Percentage of wines with quality 7 and above: {:.2f}%".format(greater_percent))

display(np.round(data.describe()))