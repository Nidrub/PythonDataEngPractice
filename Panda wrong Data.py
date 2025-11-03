import pandas as pd

df= pd.read_csv('Final_data.csv')
print(df.head().to_string())
# df.loc[2,'Gender'] = 'Testing'
# print(df.head().to_string())

'''
modified if female than woman, else is man
'''
# for x in df.index:
#     if df.loc[x,"Gender"] == 'Female':
#         df.loc[x,"Gender"] = 'Woman'
#     else:
#         df.loc[x,"Gender"] = 'Man'
# print(df.head().to_string())

'''
DELETE ROWS
'''
# for x in df.index:
#     if df.loc[x,'Gender'] == 'Female':
#         df.drop(x,inplace=True)
# print(df.head().to_string())

