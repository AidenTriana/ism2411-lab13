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


