# # #Object Oreinted programming
# # #class and object
# # #create class and object
# # class emptyclass : #Example 1 
# #        """ This is an empty class """
# #        pass

# # class numberclass : #Example 2
# #        num = 5
# # n1 = numberclass()
# # print("The number is in the class is: ",n1.num)


# # class usingfunction : #Example 3 uses constructor
# #        num1 = 200 
# #        num2 = 100
# #        def lab (self):
# #               print("This is lab session")
# #        def __init__(self , num1 , num2):
# #               self.num1 = num1
# #               self.num2 = num2
# # withobject = usingfunction(500,1000)
# # withobject.lab()
# # print(withobject.num1)
# # print(withobject.num2)

# # withobject.num1 = 2000  #modify the object property
# # print(withobject.num1)
# # del withobject.num1
# # print(withobject.num1)






# class student:
#        rollno=10
#        name='abc'
#        classname="bca"
#        def display(self):
#               print("Roll number=",s1.rollno,
#                     "Name=",s1.name,"Classname=",s1.classname)
# s1=student()
# s1.display()
# s2=student()
# s2.display()



# #Inheritance
# class Parent:
#        def parentfunc(self):
#               print("This a parent function")
# class Child(Parent):
#        def childfunc(self):
#               print("This a Child function")
# ch=Child()
# ch.parentfunc()
# ch.childfunc()


# #Multiple Inheritance
# class Parent1:
#        def parentfunc1(self):
#               print("This function belongs to parent1")
# class Parent2:
#        def parentfunc2(self):
#               print("This function belongs to parent 2")
# class Child1(Parent1,Parent2):
#        def childfunc(self):
#               print("This function belongs to child")
# ch1=Child1
# ch1.parentfunc1()
# ch1.parentfunc2()
# ch1.childfunc()


# class Parent:
#        def parentfunct(self):
#               print("This  function belongs to parent")
# class Child1(Parent):
#        def childfunc1(self):
#               print("this function belongs to child 1")
# class Child2(Child1):
#        def childfunc2(self):
#               print("This function belongs to child 2")
# child2ob=Child2()
# child2ob.parentfunct()
# child2ob.childfunc1()
# child2ob.childfunc2()


#Q1. Create a class called as person which consist of attributes name, phone no. it also consists of method which displays the attributes values. 
# Create a class called as student which inheritance from person class it consists of attribute rollno. and class name also a method which displays the attributes value. 
# create a object of a student class to access person and student class methods.
# class Person:
#     def __init__(self, name, phone):
#         self.name = name
#         self.phone = phone

#     def display_person(self):
#         print("Name:", self.name)
#         print("Phone No:", self.phone)


# class Student(Person):   # inheritance
#     def __init__(self, name, phone, rollno, classname):
#         super().__init__(name, phone)   # call parent constructor
#         self.rollno = rollno
#         self.classname = classname

#     def display_student(self):
#         print("Roll No:", self.rollno)
#         print("Class:", self.classname)


# # object creation
# s = Student("Manish", "+91 9579638450", 101, "FYBCA")

# # accessing methods
# s.display_person()
# s.display_student()


# Q2.Create a class called as animal which consist of various attributes and a method displaying the sound of the animal.
# Create a class called as cat ehich inherites from animal it also consist of methods to display the sound pfc cat .
# create a object of cat to access and display attributes and methods of both the classes.
# class Animal:
#     def __init__(self, name, color):
#         self.name = name
#         self.color = color

#     def display_animal(self):
#         print("Animal Name:", self.name)
#         print("Color:", self.color)

#     def sound(self):
#         print("Animal makes sound")


# class Cat(Animal):   # inheritance
#     def __init__(self, name, color):
#         super().__init__(name, color)

#     def sound(self):
#         print("Cat says Meow Meow")


# # object creation
# c = Cat("Cat", "White")

# # accessing methods
# c.display_animal()   # parent class method
# c.sound()            # overridden method




# Super method
class Parent:
       def __init__(self,text):
              print(text,"Parent class constructor")
class Child(Parent):
       def __init__(self):
              print("This is child class constructor")
              super().__init__("Good Evening")
childob=Child()

#Q.1

class Person:
       def display(self):
              print("Person")
class stud(Person):
       def display(self):
              print("Student")
              super().display()
s=stud()
s.display
