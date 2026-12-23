def Count_Digit(no):
    
    while(no!=0):
        count=0
        
        no=no//10
        count=count+1

    return count

def main():
    
    
    No=int(input("Enter The No:"))

    countno=Count_Digit(No)


    print("Toatal No Digit Is:",countno)
        

if __name__=="__main__":
    main()
    