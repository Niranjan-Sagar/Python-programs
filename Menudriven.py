#Write a Menu driven python program to implement all built-in functions of a list.
list_ds=[1,2,3,4,5,6]
print(list_ds)
print("Enter 1 Returns the number of items in the list.")
print("Enter 2 Returns the sum of all items in the list.")
print("Enter 3 Returns the smallest item in the list.")
print("Enter 4 Reverses the order of the list elements in place.")
num=int(input("Enter a number to choose operation: "))

if num==1:
    print(list_ds.len())
elif num==2:
    print(list_ds.sum())
elif num==3:
    print(list_ds.min())
elif num==4:
    print(list_ds.reverse())
