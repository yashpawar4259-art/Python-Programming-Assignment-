def Add(no1,no2):
    total=0
    total=no1+no2
    return total

def main():
    No1=int(input("Enter The First Number:"))
    No2=int(input("Enter The Second Number:"))

    Ans=Add(No1,No2)

    print("Addition",Ans)

if __name__=="__main__":
    main()