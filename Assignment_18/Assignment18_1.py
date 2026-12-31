def main():
    data=list()
    sum=0
    size=int(input("Enter The Size Of List:"))
    print("Size Of List Is:",size)

    for i in range(size):
        no=int(input("Enter Elements of list:"))
        data.append(no)

        sum=sum+no

        


    print(data)
    print("Addition",sum)


if __name__=="__main__":
    main()