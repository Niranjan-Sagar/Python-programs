#Display "Attendance is mandatory for lectures" if the entered number is divisible by 5 otherwise display bye see you 

print("Attendance is mandatory for lectures.")

atd=int(input("Enter your Attendace:"))
if atd >=75 and atd%5==0:
    print("You can seat for lectures.")
else:
    print("Bye! See you.")