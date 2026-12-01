import pandas as pd

print('ex1')

df = pd.read_csv('data/retail_sales.csv')
print(df.head())
print('shape:', df.shape)
print('columns:', df.columns.tolist())
print('data types:\n', df.dtypes)


print('\nex2')

south = df[df['region'] == 'South']
print('south row count:', len(south))
print(south.head())


print('\nex3')

top_5 = df.sort_values('revenue', ascending=False).head(5)
print(top_5)


print('\nex4')

big_south = df[(df['region'] == 'South') & (df['revenue'] > 100000)]
print('big south row count:', len(big_south))
print(big_south.head())

