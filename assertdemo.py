def avg1(marks):
    assert len(marks)!=0
    return sum(marks)/len(marks)
marks1=[]
print("Average:",avg1(marks1))

def avg2(marks):
    assert len(marks)!=0,"The List is empty."
    return sum(marks)/len(marks)
marks2=[53,86,77,91,78]
print("average for marks2 list:",avg2(marks2))
#program to print even or odd
# try:
#     num=int(input("Enter a number: "))
#     assert num%2==1
# except:
#     print("The entered number is even")
# else:
#     print("The entered number is odd")

#To print exception in python

# implement assert to check wheather the number is prime or not if the number
#  is prime it should display the enetered number is prime otherwise it should throw an error an ddisplay the entered numbe ris not prime
# use exception handling.

try:
    num2=int(input("Enter a number: "))
    for i in range(2,num2):
    assert num2%i!=0
except:

# Implement raise keyword to handel exception if the number is less than zero implement raise the error

class Invalid
