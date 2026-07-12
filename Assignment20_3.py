import threading

def EvenList(intergerlist):
    sum = 0
    for no in intergerlist:
        if (no%2 == 0):
            sum = sum + no
    
    print("Summation of Even integer:",sum)

def OddList(intergerlist):
    sum = 0
    for no in intergerlist:
        if (no%2 != 0):
            sum = sum + no
    
    print("Summation of Odd integer:",sum)

def main():
    Num = int(input("Enter number of elements to enter in list:"))
    Integer_list = []
    for i in range(Num):
        value = int(input(f"Enter element {i+1} :"))
        Integer_list.append(value)
    
    tobj1 = threading.Thread(target= EvenList, args= (Integer_list,))
    tobj2 = threading.Thread(target= OddList, args= (Integer_list,))

    tobj1.start()
    tobj2.start()

    tobj1.join()
    tobj2.join()



if __name__ == "__main__":
    main()
