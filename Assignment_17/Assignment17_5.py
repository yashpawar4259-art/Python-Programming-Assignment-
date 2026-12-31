def main():
    no=int(input("Enter the Number:"))
    count=0

    if no<=1:
        print("It is not prime No")
        return

    for i in range(2,no):
        if (no%i==0):
         count=count+1

    if count==0:
       print("number Is prime")
    else:
       print("Number is not Prime")
    
if __name__=="__main__":
    main()