checkeven=lambda no:(no%2==0)

def main():
    data=list()
    size=int(input("Enter Size Of list:"))
    print("Size Of list:",size)

    for i in range(size):
        no=int(input("Enter List Numbers:"))
        data.append(no)

    print(data) 
    even=list(list(filter(checkeven,data)))
    print("Even No Is:",even)



if __name__=="__main__":
    main()