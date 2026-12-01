from threading import Thread
from time import sleep
def search():
    print("searching product")
    sleep(2)
    print("product searched")
def cart():
    print("adding to cart")
    sleep(3)
    print("added")
def payment():
    print("waiting for transaction")
    sleep(4)
    print("successfull")
t1=Thread(target=search)
t2=Thread(target=cart)
t3=Thread(target=payment)
t1.start()
t2.start()
t3.start()
t1.join()
t2.join()
t3.join()
print("finished")