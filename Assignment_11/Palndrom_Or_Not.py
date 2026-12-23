def RivarseNO(no):
    riv=0
    while(no!=0):
        digit=no % 10
        riv=riv*10+digit
        no=no // 10
    return riv

def main():
    No=int(input("Enter The No:"))
    reverse=RivarseNO(No)

    if(reverse==No):
        print("It is Plaindrom")
    else:
        print("It Is Not Plaindrom")

        

    
if __name__=="__main__":
    main()