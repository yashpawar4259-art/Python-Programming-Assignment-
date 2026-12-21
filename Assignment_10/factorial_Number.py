def factorial(no):
    fact=1
    for i in range(1,no+1):
        fact=fact*i
    return fact

    

def main():
    NO=int(input("Enter The Number:"))

    ans=factorial(NO)
    print("Factorial No Is:",ans)
    

if __name__=="__main__":
    main()