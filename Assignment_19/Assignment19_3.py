import filter_map_reduce

from functools import reduce
garter=lambda no:no >=70 and no<=90

incraseno=lambda no:no+10

add=lambda no1,no2:no1+no2


def main():
    data=list()

    size=int(input("Enter Number Elemnets in List:"))

    for i in range(size):
        no=int(input("Enter List Number:"))
        data.append(no)

    print(data)

    Fdata=list(filter_map_reduce.filterX(garter,data))
    print("List After Filter:",Fdata)

    Mdata=list(filter_map_reduce.mapX(incraseno,Fdata)) 
    print("List After Map",Mdata)

    Rdata=filter_map_reduce.reduceX(add,Mdata)
    print("After Reduce List",Rdata)

    


if __name__=="__main__":
    main()