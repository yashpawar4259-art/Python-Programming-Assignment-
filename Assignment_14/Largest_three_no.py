def largestno(no1,no2,no3):
    if ((no1>no2) and (no1>no3)):
        print("First Number Are Larger",no1)
    elif (no2>no1) and (no2>no3):
         print("Second Number Are Larger",no2)
    else:
         print("third Number Are Larger",no3)
    
    
def main():
    No1=int(input("Enter First Number:"))
    No2=int(input("Enter Second Number:"))
    No3=int(input("Enter third Number:"))

    largest=largestno(No1,No2,No3)

  

if __name__=="__main__":
    main()
