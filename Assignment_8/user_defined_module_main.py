from  user_defined_module import Add
from user_defined_module import sub

def main():
    no1=int(input("Enter First No:"))
    no2=int(input("Enter second No:"))

    ans=Add(no1,no2)
    ans1=sub(no1,no2)

    print("Adiition:",ans)
    print("Substraction:",ans1)

if __name__=="__main__":
        main()
        