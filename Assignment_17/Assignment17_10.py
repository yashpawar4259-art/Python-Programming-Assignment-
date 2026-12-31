def main():
    no=int(input("Enter The Number"))
    sum=0
    while no>0:
            digit=no %10
            no=no//10
            sum =sum+digit

    print("Addition Of Digit:",sum)
        



if __name__=="__main__":
    main()
