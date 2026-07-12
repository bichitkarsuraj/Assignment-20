import threading

def EvenFactor(No):
    EvenFactors = list()
    sum = 0
    for i in range(1,No+1):
        if (No%i == 0 and i%2 == 0):
            EvenFactors.append(i)

    for no in EvenFactors:
        sum = sum + no
    
    print("Summation of Even Factor: ",sum)

def OddFactor(No):
    OddFactors = list()
    sum = 0
    for i in range(1,No+1):
        if (No%i == 0 and i%2 != 0):
            OddFactors.append(i)

    for no in OddFactors:
        sum = sum + no
    
    print("Summation of Odd Factor: ",sum)

def main():
    Num = (12,)

    tobj1 = threading.Thread(target= EvenFactor, args= Num)
    tobj2 = threading.Thread(target= OddFactor, args= Num)

    tobj1.start()
    tobj2.start()

    tobj1.join()
    tobj2.join()

    print("Exit from main!!!")

if __name__ == "__main__":
    main()