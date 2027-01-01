from threading import Thread
import time

def number():
    for i in range(1,6):
        print(i)
        time.sleep(1)
def alpha():
    for chn in ["a","b","c","d"]:
        print(chn)
        time.sleep(2)

t1=Thread(target=number)
t2=Thread(target=alpha)
t1.start()
t2.start()
t1.join()
t2.join()

print("finish")