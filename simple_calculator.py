a,b=int(input("enter first number:")),int(input("enter second number:"))
print("type a if you want to add \n type s if you want to subtract \n type m if you want to multiply \n type d if you want to divide")
operation=input("enter the operation:")
if operation=='a':
    print(f"The sum is {a+b}")
elif operation=='s':
    print(f"The difference is {a-b}")
elif operation=='m':
    print(f"The product is {a*b}")
elif operation=='d':
    print(f"The quotient is {a/b}")
else:
    print("invalid operation")
    