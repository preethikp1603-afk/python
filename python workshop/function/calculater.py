def userinput():
    first_input=int(input("enter the first number:"))
    second_input=int(input("enter the second number:"))
    return first_input,second_input

def add (a=0,b=0):
    return a+b

def sub(a=0,b=0):
    return a-b

def mult(a=0,b=0):
    return a*b

print("welcome to cal")
while True:
    print("select the choose:\n 1:Add\n 2:sub\n 3:mult\n 4:stop")
    choose=int(input("enter the choose:"))
    if(choose==1):
        x,y=userinput()
        print(f"addition of two number:{add(x,y)}")
    elif(choose==2):
        x,y=userinput()
        print(f"sub of two number:{sub(x,y)}")
    elif(choose==3):
        x, y = userinput()
        print(f"mult of two number:{mult(x, y)}")
    elif choose==4:
        print("thank you for using calculate")



