from Filter_Map_Reduce_User_Defined_Function import *

sequre_no=lambda no:no*no

def main():
    Data=list()
    
    size=int(input("Enter Size of the List:"))
    print("Size Of List:",size)

    for i in range(size):
        no=int(input("Enter The Numbers:"))

        Data.append(no)
       
        
    print(Data)   

    squre=list(mapX(sequre_no,Data))
    print("Squre No Of List",squre)
    
    
if __name__=="__main__":
    main()
