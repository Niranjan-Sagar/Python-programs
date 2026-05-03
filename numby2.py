import numpy as np

# 1. Create an array from 1 to 1000, stepping up by 100
# np.arange(start, stop, step) excludes the 'stop' value, 
# so we use 1001 to include 1000.
step_array = np.arange(1, 1001, 100)
print("Step Array:", step_array)

# 2. Create an "empty" array of 10 numbers
# Note: np.empty doesn't create zeros; it allocates memory without 
# initializing it, so you'll see "garbage" values left over from memory.
empty_array = np.empty(10)
print("\nEmpty Array (Random Memory Values):", empty_array)

# 3. Create a 2D array which stores 20 numbers
# We create 20 numbers using arange, then reshape into 4 rows and 5 columns.
# (4 * 5 = 20 elements total)
two_d_array = np.arange(20).reshape(4, 5) 
print("\n2D Array (4x5):\n", two_d_array)