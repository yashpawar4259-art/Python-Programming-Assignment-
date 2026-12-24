checkodd=lambda no:(no%2!=0)
def main():
    No1=int(input("Enter The Number:"))

    odd=checkodd(No1)

    if  odd:
        print(True)
    else:
        print(False)

if __name__=="__main__":
    main()