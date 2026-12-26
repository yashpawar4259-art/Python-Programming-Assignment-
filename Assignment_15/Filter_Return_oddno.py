from Filter_Map_Reduce_User_Defined_Function import *

checkodd=lambda no:(no!=2)

def main():
    data=list()

    size=int(input("Enter List Size:"))
    print("Size Of The List:",size)

    for i in range(size):
        no=int(input("Enter List Numbers:"))

        data.append(no)

    print(data)

    odd=list(filterX(checkodd,data))
    print("Odd NO Is:",odd)

if __name__=="__main__":
    main()