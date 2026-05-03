class InvalidSalary(Exception):
    pass
try:
    input_salary=int(input("Enter you salary: "))
    if input_salary<=0:
        raise InvalidSalary
    else:
        print("You can vote")
except InvalidSalary:
    print("Invalid Salary")