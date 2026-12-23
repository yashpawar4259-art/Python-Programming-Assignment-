def main():
    NO=int(input("Enter the Number:"))
    sum=0
   
    for i in range(NO-1,0,-1):
        if(NO%i==0):
            
            sum=sum+i

    if (sum==NO):
        print("It is Perfact Number")
    else:
        print("It is Not Perfact Number")

    

if __name__=="__main__":
    main()