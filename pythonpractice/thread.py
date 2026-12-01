from threading import Thread
def task():
    print("thread is running:")
t=Thread(target=task)
t.start()
t.join()
print("main program ends")