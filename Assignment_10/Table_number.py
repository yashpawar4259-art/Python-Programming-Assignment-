def Table(no):
    table=0
    for i in range(1,11):
        table=no*i
        print(table)
    


def main():
    No=int(input("Enter The Number:"))

    MulTable=Table(No)

    print("Multiplication Of The Table:",MulTable)

    
if __name__=="__main__":
    main()