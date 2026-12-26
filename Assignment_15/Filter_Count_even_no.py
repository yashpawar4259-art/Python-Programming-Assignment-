from Filter_Map_Reduce_User_Defined_Function import filterX,mapX,reduceX


LenEven=lambda no:no%2==0

def main():
    data=list()
    size=int(input("Enter Size Of List:"))
    print("Size Of list IS:",size)

    for i in range(size):
        no=int(input("Enter List Of Numbers"))
        data.append(no)

    print(data)

    leneven=(list(filterX(LenEven,data)))
    print("Number Of Even Number Is:",leneven)
    
if __name__=="__main__":
    main()