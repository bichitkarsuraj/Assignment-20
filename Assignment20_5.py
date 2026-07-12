import threading

def Thread1():
    print("1-50")
    for i in range(1,51):
        print(i,end=' ')
    print(" ")

def Thread2():
    print("50-1")
    for i in range(50,0,-1):
        print(i,end=' ')

def main():
    t1 = threading.Thread(target=Thread1)
    t2 = threading.Thread(target=Thread2)

    t1.start()
    t1.join()

    t2.start()
    t2.join()

if __name__ == "__main__":
    main()