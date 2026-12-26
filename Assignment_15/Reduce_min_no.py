from Filter_Map_Reduce_User_Defined_Function import *

Minimum=lambda no1,no2:no1 if no1<no2 else no2

def main():
    data=list()
    size=int(input("Enter The Size Of List:"))
    print("Size Of No is",size)

    for i in range(size):

        no=int(input("Enter The List Elements:"))
        data.append(no)

    print(data)

    min=reduceX(Minimum,data)

    print("Minimum No List:",min)

if __name__=="__main__":
    main()