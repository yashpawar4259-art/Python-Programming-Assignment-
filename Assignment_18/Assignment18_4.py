def main():
    data=list()
    size=int(input("Enter The Size Of List:"))
    for i in range(size):
        no=int(input("Enter Elements OF List:"))
        data.append(no)

    number=int(input("Enter The Number:"))
    count=0

    for i in range(len(data)):
        if data[i]==number:
            count=count+1

    print("Frquncy no:",count)

   

if __name__=="__main__":
    main()