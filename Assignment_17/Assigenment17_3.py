def main():
    fact=1
    no=int(input("Enter The Number:"))

    for i in range(1,no+1):
        fact=fact*i

    print("Factorial Is:",fact)

    

if __name__=="__main__":
    main()