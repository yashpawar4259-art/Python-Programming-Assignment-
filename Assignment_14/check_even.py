checkeven=lambda no:(no%2==0)
def main():
    No1=int(input("Enter The Number:"))

    even=checkeven(No1)

    if  even:
        print(True)
    else:
        print(False)

if __name__=="__main__":
    main()