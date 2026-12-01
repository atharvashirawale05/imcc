from threading import Thread
from time import sleep
def task():
    for i in range(1,3):
        print(i)
        sleep(1)
t=Thread(target=task)
t.start()
t.join()
print("main program ends")