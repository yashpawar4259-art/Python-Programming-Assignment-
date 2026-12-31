def main():
    data=list()

    size=int(input("Enter The Size of List:"))

    for i in range(size):
        no=int(input("Enter The Elements of List:"))
        data.append(no)

    print(data)

    minimum=min(data)
    print("Minimum Number Is:",minimum)


if __name__=="__main__":
    main()