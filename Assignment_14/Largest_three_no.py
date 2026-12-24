largestno=lambda no1,no2,no3:max(no1,no2,no3)
def main():
    No1=int(input("Enter First Number:"))
    No2=int(input("Enter Second Number:"))
    No3=int(input("Enter third Number:"))

    largest=largestno(No1,No2,No3)

    if (largest==No1):
        print("First Number Are Larger")
    elif (largest==No2):
        print("Second Number Are Larger")
    else:
        print("third Number Are Larger")



if __name__=="__main__":
    main()