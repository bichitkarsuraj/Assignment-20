import threading

def EvenNum():
    print("Even Number")
    for i in range(2,21,2):
        print(i)

def OddNum():
    print("Odd Number")
    for i in range(1,21,2):
        print(i)

def main():

    tobj1 = threading.Thread(target= EvenNum)
    tobj2 = threading.Thread(target= OddNum)

    tobj1.start()
    tobj2.start()

    tobj1.join()
    tobj2.join()

if __name__ == "__main__":
    main()