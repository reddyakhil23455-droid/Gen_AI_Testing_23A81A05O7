a=int(input("Enter a number: "))
b=int(input("Enter another number: "))

if a<=0 or b<=0:
    print("Please enter positive numbers only")
else:
    c=input("Enter the operation :")

    if c=='+':
        add=a+b
        print(f'Addition of {a} and {b} is {add}')
    elif c=='-':
        sub=a-b
        print(f'Substraction of {a} and {b} is {sub}')
    elif c=='*':
        mul=a*b
        print(f'Multiplication of {a} and {b} is {mul}')
    elif c=='/':
        div=a/b
        print(f'Division of {a} and {b} is {div}')
    else:
        print("Invalid operation")

