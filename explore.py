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

print('\nex5')

df['per_unit'] = df['revenue'] / df['quantity']
print(df.head())
print('mean per unit:', df['per_unit'].mean())

print('\nex6')

print('unique regions:', df['region'].unique())
print('region value counts:\n', df['region'].value_counts())

print('\nex7')
subset_df = df[['region', 'product', 'revenue']]
print('subset shape:', subset_df.shape)

print('\nex8')
df.to_csv('data/exported.csv', index=False)
print('saved data/exported.csv successfully')

#selfassignment1
#a boolean filter is used to select rows from the DataFrame where the 'region' column is equal to 'South'. This filter is applied using the syntax df[df['region'] == 'South'], which returns a new DataFrame containing only the rows that meet this condition.

#selfassignment2
#the difference between df['revenue'] and df[['revenue']] is that df['revenue'] returns a Series object, which is a one-dimensional array-like structure, while df[['revenue']] returns a DataFrame object, which is a two-dimensional table-like structure. The former is used when you want to work with a single column, while the latter is used when you want to maintain the DataFrame structure even for a single column selection.

#selfassignment3
# I would say that pandas is a powerful library for data manipulation and analysis in Python. It provides data structures like DataFrames and Series that make it easy to handle and analyze structured data. With pandas, you can perform a wide range of operations such as filtering, grouping, aggregating, and merging datasets. It also integrates well with other libraries like NumPy and Matplotlib, making it a versatile tool for data science tasks. Overall, pandas simplifies the process of working with data and allows for efficient data analysis and exploration.






