# Question 1: Month Number to Words
month = int(input("Enter a month number (1-12): "))

if month == 1:
    print("January")
elif month == 2:
    print("February")
elif month == 3:
    print("March")
elif month == 4:
    print("April")
elif month == 5:
    print("May")
elif month == 6:
    print("June")
elif month == 7:
    print("July")
elif month == 8:
    print("August")
elif month == 9:
    print("September")
elif month == 10:
    print("October")
elif month == 11:
    print("November")
elif month == 12:
    print("December")
else:
    print("Invalid month number! Please enter a number between 1 and 12.")



    # Question 2: Factorial of a number
def find_factorial(n):
    if n < 0:
        print("Factorial does not exist for negative numbers.")
    elif n == 0:
        print("The factorial of 0 is 1.")
    else:
        fact = 1
        for i in range(1, n + 1):
            fact = fact * i
        print("The factorial of", n, "is", fact)

num = int(input("Enter a number to find its factorial: "))
find_factorial(num)



# Question 3: Armstrong Number
def check_armstrong(n):
  
    temp = n
    digits = 0
    while temp > 0:
        digits += 1
        temp = temp // 10
        

    temp = n
    total = 0
    while temp > 0:
        digit = temp % 10
        total = total + (digit ** digits)
        temp = temp // 10
        
    if total == n:
        print(n, "is an Armstrong number.")
    else:
        print(n, "is not an Armstrong number.")

num = int(input("Enter a number to check Armstrong: "))
check_armstrong(num)








# Question 4: Reverse of a number
def reverse_number(n):
    rev = 0
    while n > 0:
        remainder = n % 10
        rev = (rev * 10) + remainder
        n = n // 10
    print("The reversed number is:", rev)

num = int(input("Enter a number to reverse: "))
reverse_number(num)





# Question 5: Prime Number
def check_prime(n):
    if n <= 1:
        print(n, "is not a prime number.")
    else:
        is_prime = True
        
        for i in range(2, (n // 2) + 1):
            if n % i == 0:
                is_prime = False
                break
                
        if is_prime:
            print(n, "is a prime number.")
        else:
            print(n, "is not a prime number.")

num = int(input("Enter a number to check if it is prime: "))
check_prime(num)



# Question 1: List Built-in Functions
my_list = []

while True:
    print("\n--- List Operations Menu ---")
    print("1. Append element")
    print("2. Insert element at index")
    print("3. Remove element")
    print("4. Sort list")
    print("5. Reverse list")
    print("6. Display list")
    print("7. Exit")
    
    choice = int(input("Enter your choice: "))
    
    if choice == 1:
        val = int(input("Enter number to append: "))
        my_list.append(val)
    elif choice == 2:
        idx = int(input("Enter index: "))
        val = int(input("Enter number to insert: "))
        my_list.insert(idx, val)
    elif choice == 3:
        val = int(input("Enter number to remove: "))
        if val in my_list:
            my_list.remove(val)
        else:
            print("Element not found.")
    elif choice == 4:
        my_list.sort()
        print("List sorted.")
    elif choice == 5:
        my_list.reverse()
        print("List reversed.")
    elif choice == 6:
        print("Current List:", my_list)
    elif choice == 7:
        break
    else:
        print("Invalid choice!")


# Question 2: Tuple Built-in Functions
my_tuple = (10, 20, 30, 20, 40, 50, 20)

while True:
    print("\n--- Tuple Operations Menu ---")
    print(f"Current Tuple: {my_tuple}")
    print("1. Count occurrences of an element")
    print("2. Find index of an element")
    print("3. Exit")
    
    choice = int(input("Enter your choice: "))
    
    if choice == 1:
        val = int(input("Enter element to count: "))
        print(f"{val} appears {my_tuple.count(val)} times.")
    elif choice == 2:
        val = int(input("Enter element to find index: "))
        if val in my_tuple:
            print(f"First index of {val} is {my_tuple.index(val)}")
        else:
            print("Element not found.")
    elif choice == 3:
        break
    else:
        print("Invalid choice!")       



        # Question 3: Dictionary Built-in Functions
my_dict = {}

while True:
    print("\n--- Dictionary Operations Menu ---")
    print("1. Add/Update Item")
    print("2. Remove Item (pop)")
    print("3. Display Keys")
    print("4. Display Values")
    print("5. Display All Items")
    print("6. Clear Dictionary")
    print("7. Exit")
    
    choice = int(input("Enter your choice: "))
    
    if choice == 1:
        key = input("Enter key: ")
        val = input("Enter value: ")
        my_dict[key] = val
    elif choice == 2:
        key = input("Enter key to remove: ")
        if key in my_dict:
            my_dict.pop(key)
        else:
            print("Key not found.")
    elif choice == 3:
        print("Keys:", my_dict.keys())
    elif choice == 4:
        print("Values:", my_dict.values())
    elif choice == 5:
        print("Items:", my_dict.items())
    elif choice == 6:
        my_dict.clear()
        print("Dictionary cleared.")
    elif choice == 7:
        break
    else:
        print("Invalid choice!")




        # Question 4: Set Built-in Functions
my_set = set()

while True:
    print("\n--- Set Operations Menu ---")
    print("1. Add element")
    print("2. Remove element (throws error if missing)")
    print("3. Discard element (safe remove)")
    print("4. Clear set")
    print("5. Display set")
    print("6. Exit")
    
    choice = int(input("Enter your choice: "))
    
    if choice == 1:
        val = int(input("Enter number to add: "))
        my_set.add(val)
    elif choice == 2:
        val = int(input("Enter number to remove: "))
        if val in my_set:
            my_set.remove(val)
        else:
            print("Element not in set.")
    elif choice == 3:
        val = int(input("Enter number to discard: "))
        my_set.discard(val)
        print("Element discarded (if it existed).")
    elif choice == 4:
        my_set.clear()
        print("Set cleared.")
    elif choice == 5:
        print("Current Set:", my_set)
    elif choice == 6:
        break
    else:
        print("Invalid choice!")






# Question 5: String Built-in Functions
my_string = input("Enter a starting string: ")

while True:
    print("\n--- String Operations Menu ---")
    print(f"Current String: '{my_string}'")
    print("1. Convert to UPPERCASE")
    print("2. Convert to lowercase")
    print("3. Convert to Title Case")
    print("4. Count occurrences of a character/word")
    print("5. Replace a word/character")
    print("6. Exit")
    
    choice = int(input("Enter your choice: "))
    
    if choice == 1:
        print("Result:", my_string.upper())
    elif choice == 2:
        print("Result:", my_string.lower())
    elif choice == 3:
        print("Result:", my_string.title())
    elif choice == 4:
        sub = input("Enter string to count: ")
        print(f"Count: {my_string.count(sub)}")
    elif choice == 5:
        old = input("Enter old word: ")
        new = input("Enter new word: ")
        my_string = my_string.replace(old, new)
        print("Updated String:", my_string)
    elif choice == 6:
        break
    else:
        print("Invalid choice!")