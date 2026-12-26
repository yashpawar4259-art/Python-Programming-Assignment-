from Filter_Map_Reduce_User_Defined_Function import *

product_No=lambda no1,no2:no1*no2

def main():
    Data=list()
    
    size=int(input("Enter Size of the List:"))
    print("Size Of List:",size)

    for i in range(size):
        no=int(input("Enter The Numbers:"))

        Data.append(no)
       
        
    print(Data)   

    product=reduceX(product_No,Data)
    print("Product Of Elements:",product)
    
    
if __name__=="__main__":
    main()
