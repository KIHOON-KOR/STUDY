# 내 프로세스 이름을 알아보자 

import psutil
from multiprocessing import Process
import os

def myname():
    print('프로세스 아이디: ',os.getpid())
    print('부모프로세스 아이디:',os.getppid())

if __name__ == '__main__':
    print('🔥 현재 나의 프로세스 아이디:',os.getpid())
    child = Process(target=myname).start()

for proc in psutil.process_iter() :

    ps_name = proc.name()

    if "Python" in ps_name:
        print(ps_name, proc.pid)