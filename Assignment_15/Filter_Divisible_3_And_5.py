Divisibleno=lambda no1:(no1%3==0 and no1%5==0)   

def main():
    data=list()

    size=int(input("Enter The Size Of List:"))
    print("Size Of The List:",size)

    for i in range(size):
        no=int(input("Enter Number OF List:"))
        data.append(no)

    print(data)

    number=list(filter(Divisibleno,data))
    print("the Number Are Divisble 3 And 5 Is:",number)




if __name__=="__main__":
    main()