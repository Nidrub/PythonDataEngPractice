import pandas as pd

# basically dataset dictionary
myDataSet={
    'cars': ["BMW", "Volvo", "Ford"], # they need to have a same amount as the list bellow
    'passing':[3,7,2],
    'test': 'name' # this will be given to all of them
}
myvar = pd.DataFrame(myDataSet)
print('dictionary keys, are Columns, the list values are Rows')
print(myvar)
print('-- version of pandas')
print(pd.__version__)

"""
What is a Series?
A Pandas Series is like a column in a table.

It is a one-dimensional array holding data of any type.
"""
print('------Series')
a = [1, 7, 2]

myvar2 = pd.Series(a)

print(myvar2)

print ('----labels')
"""
Labels
If nothing else is specified, the values are labeled with their index number. First value has index 0, second value has index 1 etc.

This label can be used to access a specified value.
Return the first value of the Series:
"""
print(myvar2[1])
print('-------create labels')
"""
Create Labels
With the index argument, you can name your own labels.

Example
Create your own labels:
"""
myvar3 = pd.Series(a, index = ["x", "y", "z"])
print(myvar3)
print('-return the value of Y (also you created your own labels)')
print(myvar3["y"])

print("-----Key/Value Objects as Series")
"""
Key/Value Objects as Series
You can also use a key/value object, like a dictionary, when creating a Series.

Example
Create a simple Pandas Series from a dictionary:
"""
calories = {"day1": 420, "day2": 380, "day3": 390}
myvar4 = pd.Series(calories)
print(myvar4)
print('---------myvar5')
"""
Create a Series using only data from "day1" and "day2":
"""
myvar5 = pd.Series(calories, index = ["day1", "day2"])
print(myvar5)

"""
DataFrames
Data sets in Pandas are usually multi-dimensional tables, called DataFrames.

Series is like a column, a DataFrame is the whole table.

Example
Create a DataFrame from two Series:
"""
print("----Create DataFrame")
data = {
  "calories": [420, 380, 390],
  "duration": [50, 40, 45]
}
myvar6 = pd.DataFrame(data)
print(myvar6)