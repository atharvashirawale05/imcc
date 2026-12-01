import threading
import time
ordered_process=0
lock=threading.Lock()
def verify_order():
    global ordered_process
    for i in range(3):
        print(f"{threading.current_thread().name}:verifying order{i+1}")
        time.sleep(3)
        lock.acquire()
        ordered_process+=1
        lock.release()
def process_payment():
    global ordered_process
    for i in range(3):
        print(f"{threading.current_thread().name}:processing paymemnt {i+1}")
        time.sleep(1)
        lock.acquire()
        ordered_process+=1
        lock.release()
def update_inventory():
    global ordered_process
    for i in range(3):
        print(f"{threading.current_thread().name}:updating invemtory {i+1}")
        time.sleep(1.5)
        lock.acquire()
        ordered_process+=1
        lock.release()  

t1=threading.Thread(target=verify_order,name="verification thread")
t2=threading.Thread(target=process_payment,name="payment thread")
t3=threading.Thread(target=update_inventory,name="order thread")
t1.start()
t2.start()
t3.start()
t1.join()
t2.join()
t3.join()
print("finished")
print("order proceessee",ordered_process)