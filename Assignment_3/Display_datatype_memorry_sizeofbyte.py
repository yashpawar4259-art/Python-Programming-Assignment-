import sys
def dispaly():
    number=input("Enter number")
    print("DataType:",type(number))
    print("Memory",id(number))
    print("Size Of Byte",sys.getsizeof(number))

def main():
    dispaly()

if __name__=="__main__":
    main()

