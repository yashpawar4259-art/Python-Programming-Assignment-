def main():
    No=int(input("Enter The Number:"))

    if((No%3==0) and (No%5==0)):
        print("Number Is Divisible 3 And 5")
    else:
        print("Number Is not Divisible 3 And 5")


if __name__=="__main__":
    main()