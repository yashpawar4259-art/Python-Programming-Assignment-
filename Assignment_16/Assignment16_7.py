def divisible(no):
    if(no%5==0):
        return True
    else:
        return False
    


def main():
    No=int(input("Enter The Number:"))
    ans=divisible(No)
    print(ans)


if __name__=="__main__":
    main()