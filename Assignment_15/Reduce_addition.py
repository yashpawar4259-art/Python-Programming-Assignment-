from Filter_Map_Reduce_User_Defined_Function import *


addition=lambda a,b:a+b
def main():
    data=list()

    size=int(input("Enter Size Of The List:"))
    print("Size Of List",size)

    for i in range(size):
        no=int(input("Enter The List Number:"))
        data.append(no)

    print(data)

    add=reduceX(addition,data)

    print("Addition Is:",add)


if __name__=="__main__":
    main()