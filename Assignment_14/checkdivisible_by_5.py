divisible5=lambda no:(no%5==0)

def main():
    No1=int(input("Enter The Number:"))
    check=divisible5(No1)
    if check:
        print(True)
    else:
        print(False)
if __name__=="__main__":
    main()