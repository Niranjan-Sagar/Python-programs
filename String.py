#create a string using double quotes
string1="python programmming"
#create a string using single quotes
string1='python programming'
name="python"
print(name)
message="i love python"
print(message)
#Access String Characters in python
#1.Indexing
message='Hello'
#access 1st index element
print(message[1])#"e"
#2.Use of negative index
message='hello'
#access the forurth last element
print(message[-4])#"e"
3.#Slicing
message ='Hello'
#access character from 1st index to 3rd index
print(message[1:4])#"eli"

#String are immutable
message='Hello Everyone'
message[0]='M' #Error
print(message)

#We can use variable name
meassage='Good Morning'
#assign new string to message variable
message='Hello Everyone'
print(message)#prints "Hello Everyone"

#Operation on string--Compare two strings
str1="Hello,World"
str2="I love Python"
str3="Hello,World!"
#compare str1 and str2
print(str1==str2)
#compare str 1 and str3
print(str1==str3)

str1="PYTHON Language"
print(len(str1))
print(str1.lower())
print(str1.upper())

str1="Java is Object-Oriented and Java is Portable"
#Calling function
str2=str1.replace("Java","Python")
#replaces all the occurence
#Displaying result
print("Old String: \n",str1)
print("New String: \n",str2)

str3=str1.replace("Java","Python",1)
#replaces first occurence only
#Displaying result
print("\n Old String: ",str1)
print("\n New String: ",str2)