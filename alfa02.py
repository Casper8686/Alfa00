import threading
import time

def kerja():
    for i in range(5):
        print("Thread:", i)
        time.sleep(1)

t = threading.Thread(target=kerja)

t.start()

print("Main jalan terus")

t.join()