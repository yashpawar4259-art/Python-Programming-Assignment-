def Area(no1,no2=3.14):
    toatal=0
    toatal=no1*no2*3.14
    return toatal

def main():
    radius=int(input("Enter The Radius Of Circle:"))

    ans=Area(radius)#by default argument

    print("Area Of circle:",ans)

    

if __name__=="__main__":
    main()