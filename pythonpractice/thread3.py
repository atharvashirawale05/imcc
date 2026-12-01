from threading import Thread
from time import sleep
def number():
    for i in range(1,6):
        print(i)
        sleep(2)
def alphabet():
    for ch in['A','B',"C","D","E","F"]:
        print(ch)
        sleep(1)
t1=Thread(target=number)
t2=Thread(target=alphabet)
t1.start()
t2.start()
t1.join()
t2.join()
print("finished")