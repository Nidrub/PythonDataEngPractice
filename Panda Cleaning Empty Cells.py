import pandas as pd
'''
The fillna() method allows us to replace empty cells with a value

'''
df = pd.read_csv('Final_data.csv')
# return panda with no empty cells
# new_df = df.dropna()
# print(new_df.to_string())

#remove all rows with NuLL values:
# df.dropna(inplace=True)
# print(df.to_string())


# Replace NULL values with the number 130:
# df.fillna(130, inplace=True)
# print(df.to_string())

'''
Replace Only For Specified Columns
The example above replaces all empty cells in the whole Data Frame.

To only replace empty values for one column, specify the column name for the DataFrame:
'''
