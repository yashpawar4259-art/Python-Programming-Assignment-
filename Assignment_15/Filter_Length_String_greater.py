from Filter_Map_Reduce_User_Defined_Function import *

StringGrater=lambda name: (len(name)>5)

def main():
    data=list()

    size=int(input("Enter The Size Of List:"))
    print("Size Of The List:",size)

    for i in range(size):
        no=input("Enter Name OF List:")
        data.append(no)

    print(data)

    name=list(filterX(StringGrater,data))
    print("Name Are Greater Than 5 Length",name)

if __name__=="__main__":
    main()