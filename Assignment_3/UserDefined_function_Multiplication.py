def multiplication(value1,value2):
    toatal=0
    toatal=value1*value2
    return toatal

def main():

    NO1=int(input("Enter First NO:"))
    NO2=int(input("Enter Second NO:"))

    ans=multiplication(NO1,NO2)
    print("Total Multiplication:",ans)
    

if __name__=="__main__":
    main()