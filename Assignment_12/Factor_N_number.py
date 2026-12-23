

def main():

    No1=int(input("Enter The Number:"))
    factor=1
    for i in range(1,No1+1):
        if(No1%i==0):
            print(i)

   
if __name__=="__main__":
    main()