from multiprocessing import Process
import os

def func():
    print('안녕, 나는 실험용으로 만들어본 함수야')
    print('나는 프로세스 아이디: ',os.getpid())
    print('나는 부모프로세스 아이디:',os.getppid())

if __name__ == '__main__':
    print('06.py 프로세스 아이디:',os.getpid())
    child1 = Process(target=func)
    child1.start() 
    child2 = Process(target=func)
    child2.start()
    child3 = Process(target=func)
    child3.start()