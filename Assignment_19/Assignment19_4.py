import filter_map_reduce
from functools import reduce 

chkeven=lambda no: no % 2==0

squre=lambda no:no**2

addition=lambda no1,no2:no1+no2




def main():
    data=list()
    size=int(input("Enter The Number of List:"))

    for i in range(size):
        no=int(input("Enter The List Elements:"))
        data.append(no)

    print(data)

    Fdata=list(filter_map_reduce.filterX(chkeven,data))
    print("List After Filter ",Fdata)

    Mdata=list(filter_map_reduce.mapX(squre,Fdata))
    print("List After Map ",Mdata)

    Rdata=filter_map_reduce.reduceX(addition,Mdata)
    print("List After Reduce ",Rdata)


if __name__=="__main__":
    main()