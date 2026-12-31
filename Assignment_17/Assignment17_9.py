def main():
    no=int(input("Enter The Number:"))
    count=0

    while no>0:
        no=no // 10
        count=count+1

    print("Count Is:",count)

    


if __name__=="__main__":
    main()