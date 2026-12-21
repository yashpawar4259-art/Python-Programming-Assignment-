def odd(no):
    print("Even No Is:")
    
    for i in range(1,no+1):
        if(i%2==0):
            print(i)

def main():
    NO=int(input("Enter The Number:"))
    odd(NO)
     

if __name__=="__main__":
    main()