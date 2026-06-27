import socket as s
import threading as t
from queue import Queue

fila = Queue()

def testar_porta(fila):
    while True:
        ss = s.socket(s.AF_INET, s.SOCK_STREAM)
        tarefa = fila.get()
        ss.settimeout(1)
        if tarefa is None:
            break
        try:
            resultado = ss.connect_ex((ip, port))
            if resultado == 0:
                print (f"IP {ip} - PORT {port} ABERTA")

                try:
                    banner = ss.recv(1024) 
                    if banner:
                        print(f"└─> {banner.decode(errors='ignore').strip()})")
                except:
                    pass
        except:
            pass
        finally:
            ss.close()

def escanear_porta():
    ip = input("Informe o IP desejado:")
    threads = []
    for port in range(1, 100):
        fila.put((ip, port))
    for worker in range(10):
        thread2 = t.Thread(target=testar_porta, args=(fila, ))
        thread2.start()
        threads.append(thread2)
    for end in range(10):
        fila.put(None)
    for thread2 in threads:
        thread2.join()

escanear_porta()