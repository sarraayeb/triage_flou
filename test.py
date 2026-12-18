import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv('train.csv')

print(df.head())
print(df.tail())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)
df.info()
print(df.isnull().sum())
print(df.describe())

sns.countplot(x='triage_acuity', data=df)
plt.savefig('triage_distribution.png')
plt.close()