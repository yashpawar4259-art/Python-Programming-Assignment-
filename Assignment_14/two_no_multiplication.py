mul=lambda no1,no2:no1*no2
def main():
    No1= int(input("Enter The First Number: "))
    No2= int(input("Enter The Second Number: "))

    ans=mul(No1,No2)

    print("Multiplication is:",ans)

if __name__=="__main__":
    main()