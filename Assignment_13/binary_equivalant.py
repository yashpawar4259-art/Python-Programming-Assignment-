def main():
    no=int(input("Ente The number:"))
    binary=0
    palce=1
    while(no!=0):
        remider=no % 2
        binary=binary+remider*palce
        palce=palce*10
        no=no//2

    print("Binaary Equivalant:",binary)



if __name__=="__main__":
    main()
