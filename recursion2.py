#To implement recursion display sum of n numbers 
def Sum(n):
    if n==0:
        return 0
    else:
        return (n+Sum(n-1))
n=5
print("The Sum of",n,"is",Sum(n))
