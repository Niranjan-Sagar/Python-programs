# print(dir(locals()["__builtins__"]))
#Exception Handling in Python
# try:
#      num = 10
#      denom = 0
#      divresult = num/denom
#      print(divresult)
# except:
#      print("Denominator cannot be 0")

# try:
#      num=int(input("Enter a number: "))
#      if num%2==0:
#              print(num," is even")
# except:
#              print(num," is a odd.")
# #finally block
# try:
#     num = 10
#     denom = 7
#     result = num/denom
#     print(result)
# except:
#     print("Denominator cannot be 0")
# finally:
#     print("This is finally block")

# # To print exception in python
# try:
#     res=10/0
#     print("in try ")
# except Exception as e:
#     print(e)

# program to print the number is even or odd
# try:
#     num = int(input("Enter a number: "))
#     assert num % 2 == 1#Assigned if not = 1 it throws error
#     print("The entered number is odd")

# except:
#     print("The entered number is even")

# try:
#     num=int(input("Enter anumber: "))
#     assert num>0
#     print("Number is Positive.")
# except:
#     print("Number not positive.")

#Using more than one except block for handling
#specific exceptions
# try:
#     ndiv=12/0
#     print(ndiv)
#     num = [1,2,3,4,5]
#     print(num[5])
# except ZeroDivisionError:
#     print("Denominator 0 Nahi hona mangata")
# except IndexError:
#     print("Index is Out of Bound(index tk hi hai bhaya 5 kaise print honga)")

# Raising exceptions
# Example 1
num=5
# if not type(num) is str:
#     raise TypeError("Only Strings are allowed!!")

if type(num) is int:
    raise TypeError("Only Strings are allowed!!")