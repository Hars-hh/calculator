choice =int (input("\n 1.add \n  2.subtract  \n  3.divide \n  4.multiply  \n"))
a=int(input("enter a number value:" ))
b=int(input("enter a number value: "))

if choice==1:
    print(a+b)
elif choice==2:
    print(a-b)
elif choice==3:
    print(a/b)
elif choice==4:
    print(a*b)
else :
    print("you entered wrong input")
