min= lambda no1,no2:no1<no2
def main():
    No1=int(input("Enter The First No:"))
    No2=int(input("Enter The Second No:"))

    minno=min(No1,No2)
    if (minno==True):
        print("The First No is Minimum")
    else:
        print("The Second No is Minimum")


if __name__=="__main__":
    main()
    