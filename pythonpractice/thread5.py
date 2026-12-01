from  threading import Thread
from time import sleep
def sqaure(num):
    print(f"square:{num*num}")
    sleep(1)
def cube(num):
    print("cube:",num*num*num)
    sleep(2)
t1=Thread(target=sqaure,args=(4,))
t2=Thread(target=cube,args=(4,))
t1.start()
t2.start()
t1.join()
t2.join()
print("finish")
