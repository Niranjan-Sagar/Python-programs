#fabonccie
def fabonnaci(n):
    if n==0:
        return 1
    elif n==1:
        return 2
    elif n>1:
        n=n+fabonnaci(n-1)
n=3
print("The fabonnaci of",n,"is",fabonnaci(n))


