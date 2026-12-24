from functools import reduce
Minimum=lambda no1,no2:no1 if no1<no2 else no2

def main():
    data=list()
    size=int(input("Enter The Size Of List:"))
    print("Size Of No is",size)

    for i in range(size):

        no=int(input("Enter The List Elements:"))
        data.append(no)

    print(data)

    min=reduce(Minimum,data)

    print("Minimum No Is:",min)

if __name__=="__main__":
    main()