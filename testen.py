import pandas as pd

df = pd.read_csv('recepten.csv', sep = ';', encoding = 'utf-8')
print(df.columns)
