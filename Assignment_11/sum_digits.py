def Sum_Digits(no):
    sum=0
    while(no!=0):
        digit=no%10
        sum=sum+digit
        no=no//10

     
    return sum
def main():

    No=int(input("Enter the no:"))
   
    sum=Sum_Digits(No)
    

    
    print("Sum of Digits:",sum)


if __name__=="__main__":
    main()