import threading

counter = 0

def Add():
    global counter
    for i in range(100000):
        counter += 1

def Sub():
    global counter
    for i in range(100000):
        counter -= 1

thread1 = threading.Thread(target=Add)
thread2 = threading.Thread(target=Sub)

thread1.start()
thread2.start()

thread1.join()
thread2.join()

print(counter)