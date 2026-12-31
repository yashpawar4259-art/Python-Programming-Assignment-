def main():
    sum=0
    no=int(input("Enter The Number:"))

    for i in range(1,no):
        if no%i==0:
            sum=sum+i


    print("Addition Of Factors:",sum)

if __name__=="__main__":
    main()