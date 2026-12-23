def Prime(no):
    if (no<=1):
       print("it is not prime")
       return

    for i in range(2,no):
        if(no%i==0):
            print("it is not prime")
            return

    print("it is prime")
           

def main():
    NO=int(input("Enter The Number:"))
    Prime(NO)

if __name__=="__main__":
    main()