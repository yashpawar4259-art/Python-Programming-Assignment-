
def main():
    data=list()
    size=int(input("Enter The Size Of list:"))
    for i in range(size):
        no=int(input("Enter The elements list:"))
        data.append(no)

    print(data)
    maximum=max(data)

    print("maximum No is",maximum)



if __name__=="__main__":
    main()