add=lambda no1,no2:no1+no2
def main():
    No1= int(input("Enter The First Number: "))
    No2= int(input("Enter The Second Number: "))

    ans=add(No1,No2)

    print("Addition is:",ans)

if __name__=="__main__":
    main()