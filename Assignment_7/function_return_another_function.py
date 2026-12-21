def add(value1,value2):
    result=0
    result=value1+value2
    return result 

def value(n1,n2):
    return add(n1,n2)

def main():
    no1=int(input("Enter First No:"))
    no2=int(input("Enter Second NO:"))

    result=value(no1,no2)
    print("Addition of 2 no:",result)

if __name__=="__main__":
    main()
    

    

