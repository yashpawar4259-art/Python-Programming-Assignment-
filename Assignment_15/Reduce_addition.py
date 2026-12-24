from functools import reduce

addition=lambda a,b:a+b
def main():
    data=list()

    size=int(input("Enter Size Of The List:"))
    print("Size Of List",size)

    for i in range(size):
        no=int(input("Enter The List Number:"))
        data.append(no)

    print(data)

    add=reduce(addition,data)

    print("Addition Is:",add)


if __name__=="__main__":
    main()