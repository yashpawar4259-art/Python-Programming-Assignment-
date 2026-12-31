import Assignment17_1Arithmatic_module

def main():
    no1=int(input("Enter The First Number:"))
    no2=int(input("Enter The Second Number:"))

    add=Assignment17_1Arithmatic_module.addition(no1,no2)
    sub=Assignment17_1Arithmatic_module.substarction(no1,no2)
    mul=Assignment17_1Arithmatic_module.multiplication(no1,no2)
    div=Assignment17_1Arithmatic_module.division(no1,no2)


    print("Addition:",add)
    print("Substraction",sub)
    print("Multiplication",mul)
    print("Division",div)

if __name__=="__main__":
    main()