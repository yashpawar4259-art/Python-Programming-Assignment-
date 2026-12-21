def ChGreater(no1,no2):

    if (no1>no2):
        return no1
    else:
       return no2

def main():
    No1=int(input("Enter No 1:"))
    No2=int(input("Enter No 2:"))

    ans=ChGreater(No1,No2)

    print("Greater NO is:",ans)


if __name__=="__main__":
    main()