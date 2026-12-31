import MarvllousNum

def ListPrime(elemnts):
    sum=0
    
    for i in range(len(elemnts)):
        result=MarvllousNum.chkprime(elemnts[i])

        if result==True:

            sum=sum+elemnts[i]
    return sum

def main():

    data = list()

    size = int(input("Enter The Size Of List: "))

    for i in range(size):

        no = int(input("Enter Elements Of List: "))
        data.append(no)

    addprime = ListPrime(data)

    print("Addition of Prime Numbers:", addprime)
    
if __name__=="__main__":
    main()
