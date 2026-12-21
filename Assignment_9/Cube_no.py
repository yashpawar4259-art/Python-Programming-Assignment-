def CubeNo(No):
    
    cube=0
    cube=No*No*No

    return cube


def main():
    no=int(input("Enter The No:"))

    cube=CubeNo(no)

    print("Cube Of The No:",cube)


if __name__=="__main__":
    main()