def add(n1,n2):
    return n1+n2
def sub(n1,n2):
    return n1-n2
def mul(n1,n2):
    return n1*n2
def div(n1,n2):
    return n1/n2
def mod(n1,n2):
    return n1%n2
def avg(n1,n2):

    return (n1+n2)/2
def pow(n1,n2):
    return n1**n2

print("1 : addition")
print("2 : subtraction")
print("3 : multiplication")
print("4 : division")
print("5 : mod")
print("6 : average")
select_number=int(input("Enter your choice in 1 to 6 : "))
n1=int(input("enter the first number : "))
n2=int(input("enter the second number : "))
if select_number==1:
    print(add(n1,n2))
elif select_number==2:
    print(sub(n1,n2))
elif select_number==3:
    print(mul(n1,n2))
elif select_number==4:
    print(div(n1,n2))
elif select_number==5:
    print(mod(n1,n2))
elif select_number==6:
    print(avg(n1,n2))

