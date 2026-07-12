import threading

def Small(Str):
    count = 0

    for i in range(len(Str)):
        if(Str[i].islower()):
            count += 1
    
    print("Number of lower characters:",count)
    print("Thread ID:",threading.get_ident())
    print("Thread name:",threading.current_thread().name)

def Capital(Str):
    count = 0

    for i in range(len(Str)):
        if(Str[i].isupper()):
            count += 1
    
    print("Number of upper characters:",count)
    print("Thread ID",threading.get_ident())
    print("Thread name:",threading.current_thread().name)

def Digits(Str):
    count = 0

    for i in range(len(Str)):
        if(Str[i].isdigit()):
            count += 1
    
    print("Number of numerical digits:",count)
    print("Thread ID:",threading.get_ident())
    print("Thread name:",threading.current_thread().name)

def main():
    Str = input("Enter a string:")

    tobj1 = threading.Thread(target= Small,args= (Str,))
    tobj2 = threading.Thread(target= Capital,args= (Str,))
    tobj3 = threading.Thread(target= Digits,args= (Str,))

    tobj1.start()
    tobj2.start()
    tobj3.start()

    tobj1.join()
    tobj2.join()
    tobj3.join()

if __name__ == "__main__":
    main()