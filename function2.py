def add2(n1=2,n2=5):
    res2=n1+n2
    print("The addition of two numbers with default values:",res2)
    add2(11,13)
    add2(27)
    add2()

#use of keyword arguments
def dispaly(fname,lname):
    print('First Name:',fname)
    print('last Name:',lname)
dispaly(lname='KKK',fname='DDD')
#use of arbitary arguments,programs to find sum of multiple
def add3(*numbers):
    result=0
    for num in numbers:
        result=result+num
    print("Addition=",result)
