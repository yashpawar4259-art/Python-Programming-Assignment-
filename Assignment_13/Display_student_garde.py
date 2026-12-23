def main():
    marak=int(input("Enter Marak Of Student: "))

    if(marak>=75):
        print("Distinction")
    elif(marak>=60):
        print("First Class")

    elif(marak>=50):
        print("Second Class")

    else:
        print("Student Are Fail")

if __name__=="__main__":
    main()