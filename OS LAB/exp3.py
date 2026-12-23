
import os
 
print("Process ID:", os.getpid())
print("Parent Process ID:", os.getppid())

import os
 
print("Parent Process")
print("Parent PID:", os.getpid())
 
pid = os.fork()
 
if pid == 0:
    print("Child Process")
    print("Child PID:", os.getpid())
    print("Parent PID:", os.getppid())
else:
    print("Child PID:", pid)

import os
import time

pid = os.fork()
 
if pid == 0:
    print("Child Process Started")
    print("Child PID:", os.getpid())
    time.sleep(2)
    print("Child Process Finished")
else:
    print("Parent Process Waiting")
    os.wait()
    print("Parent Process Resumed")
    print("Parent Process PID:", os.getpid())

import os
 
print("Before exec()")
os.execvp("echo", ["echo", "New program executed using exec()"])

src = open("source.txt", "r")
dst = open("destination.txt", "w")
 
dst.write(src.read())
 
src.close()
dst.close()
 
print("File copied successfully")