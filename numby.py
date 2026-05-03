import numpy as np
import pandas as pd   # added this line to fix error

# create a list named list1
list1 = [22, 43, 64, 85]
# create numpy array using list1
arrayvar = np.array(list1)
print(arrayvar)

arrayvar1=np.array([22, 43, 64, 85])
print(arrayvar1)
# create an array with 5 elements filled with zeros
array1 = np.zeros(5)
print(array1)

# create an array with values from 0 to 4
array1 = np.arange(5)
print("Using np.arange(5):", array1)
# create an array with values from 1 to 8 with a 
# step of 2
array2 = np.arange(1, 9, 2)
print("Using np.arange(1, 9, 2):",array2)

# generate an array of 5 random numbers
array1 = np.random.rand(5)
print(array1)

# create an empty array of length 4
array1 = np.empty(4)
print(array1)

# create a 2D array with 2 rows and 4 columns
array1 = np.array([[1, 2, 3, 4],
                  [5, 6, 7, 8]])
print(array1)

#In Pandas, we can explicitly specify
# the data type of array elements.
# creating a pandas.array of integers
array_int = pd.array([1, 2, 3, 4, 5], dtype='int')
print(array_int)
print()

# creating a pandas.array of floating-point numbers
array_float = pd.array([1.1, 2.2, 3.3, 4.4, 5.5], 
                       dtype='float')
print(array_float)
print()

# creating a pandas.array of strings
array_string = pd.array(['apple', 'banana', 'cherry', 'date'], dtype='str')
print(array_string)
print()

# creating a pandas.array of boolean values
array_boolean = pd.array([True, False, True, False], 
                         dtype='bool')
print(array_boolean)
print()

# create a Pandas array
arrayp = pd.array([18, 20, 19, 21, 22])

# create a Pandas series from the Pandas array
series_array = pd.Series(arrayp)
print(series_array)
