import pandas as pd
import numpy as np
from matplotlib import pyplot as plt
import matplotlib as mpl
mpl.rcParams['figure.figsize'] = (20, 10)

df = pd.read_csv('D:/Varath/Bengaluru_House_Data.csv')
#print(df.head())
#print(df.shape)
#print(df.groupby('area_type')['area_type'].agg('count'))
df1 = df.drop(['area_type', 'society', 'balcony','availability'], axis='columns')
#print(df1.head())
#print(df1.isnull().sum())
df2 = df1.dropna()
#print(df2.isnull().sum())
#print(df2.shape)
#print(df2['size'].unique())
df2['bhk'] = df2['size'].apply(lambda x: int(x.split(' ')[0]))
# print(df2.head())
# print(df2['bhk'].unique())
# print(df2[df2.bhk > 20])


