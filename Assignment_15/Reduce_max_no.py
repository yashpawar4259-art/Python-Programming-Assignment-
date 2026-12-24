from functools import reduce

Maximum=lambda no1,no2:no1 if no1>no2 else no2

def main():
    data=list()

    size=int(input("Enter The Size Of The List:"))
    print("Size Of List Is:",size)

    for i in range(size):
        no=int(input("Enter The List Number:"))
        data.append(no)

    print(data)

    max=reduce(Maximum,data)

    print("Maximum No List:",max)



if __name__=="__main__":
    main()
