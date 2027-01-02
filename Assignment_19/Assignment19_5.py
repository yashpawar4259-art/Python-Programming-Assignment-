import filter_map_reduce
from functools import reduce
def prime_no(no):
    result=list()
   
    if no <2:
        return False

    for i in range(2,no):
            if no %i==0:
                return False

    return True

   

multiply=lambda no:no*2

def maximum(a, b):
    if a > b:
        return a
    return b


def main():
    data=list()
    size=int(input("Enter The Number of List:"))
    
    for i in range(size):
        no=int(input("Enter The List Elements:"))
        data.append(no)
    
    print(data)

    Fdata=list(filter_map_reduce.filterX(prime_no,data))
    print("List After Filter: ",Fdata)

    Mdata=list(filter_map_reduce.mapX(multiply,Fdata))
    print("List After Map: ",Mdata)

    Rdata=filter_map_reduce.reduceX(maximum,Mdata)
    print("After Reduce: ",Rdata)
    


if __name__=="__main__":
    main()