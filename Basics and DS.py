#Data Structure in python
#1.List
#Create a list

list_ds = [] #create empty list
print(list_ds)
list_ds=[5,6,7,'list-data',5.555] #creating list with
print(list_ds)

#operations on list
#Adding elements in the list
list_ds=[5,6,7]
print(list_ds)
list_ds.append([123,45]) #adds the data with separate sublist
print(list_ds)
list_ds.extend([567,'example-extend']) #adds the data without sublist
print(list_ds)
list_ds.insert(5,'example-of-insert-func')  #inserts data into given index
print(list_ds)

#Accessing elements in the list
list_ds=[5,6,7, 'acess-the-elements',4.55,20,50]
#for <variable name> in <sequence>:
for value in list_ds:
  print(value)
  print(list_ds)
  print(list_ds[2])
  print(list_ds[0:3])
  print(list_ds[::-1])  #reverse the list

  list_ds=[5,6,7,'example-del',6.55,20,30]
  del list_ds[5] #delete element at index 5
  print(list_ds)
  list_ds.remove('example-del') #remove element with value
  print(list_ds)
  poped =list_ds.pop(1) #pop element from list
  print('popped value: ',poped,
        'Remaining elements',list_ds)
list_ds.clear() #empty the list
print(list_ds)












# Tuples
#Creating tuple
tuple_ds=()
type(tuple_ds)
tuple_ds = (1, 2, 3,4,5) 
print(tuple_ds)
tuple_ds=(12,)
type(tuple_ds)
print(tuple_ds)
#Accessing tuple
tuple_ds = (1, 2, 3,4,5,'tuple_example',5.55) 
print(tuple_ds)
for t in tuple_ds:
    print(t)
print(tuple_ds)
print(tuple_ds[0])
print(tuple_ds[:])
print(tuple_ds[5][4])

#Appending tuple
tuple_ds = (1, 2, 3,4,5,'tuple_example',5.55) 
tuple_ds = tuple_ds + (23, 24, 25) #add elements
print(tuple_ds)
#tuple_ds[2]=100 #you can't change the element in the tuple
print(tuple_ds)
nestuple = (12,14,15, [50, 80, 70], "Good Afternoon")
print(nestuple)
nestuple[3][1] = 100
print(nestuple)
deltuple=(10,20,30,40,50)
print(deltuple)
del deltuple
print(deltuple)