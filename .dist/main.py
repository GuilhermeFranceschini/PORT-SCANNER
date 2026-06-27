import socket as s
import threading as t
from queue import Queue

fila = Queue()
lock_print = t.Lock()
servicos ={
        21: "FTP",
        22: "SSH",
        23: "TELNET",
        25: "SMTP",
        53: "DNS",
        80: "HTTP",
        110: "POP3",
        143: "IMAP",
        443: "HTTPS",
        445: "SMB",
        3306: "MYSQL",
        5432: "POSTGRESQL",
        6379: "REDIS",
        8080: "HTTP-ALT"
        }

def testar_porta(fila, resultados_thread, lock_resultados_thread):
    while True:
        ss = s.socket(s.AF_INET, s.SOCK_STREAM)
        tarefa = fila.get()
        ss.settimeout(0.3)
        if tarefa is None:
            break
        ip, port = tarefa 
        try:
            resultado = ss.connect_ex((ip, port))
            servico = servicos.get(port, "Desconhecido")
            status = "ABERTA" if resultado == 0 else "FECHADA"
            with lock_resultados_thread:
               resultados_thread.append((ip, port, servico, status))
            if resultado == 0:
                try:
                    banner = ss.recv(1024) 
                    if banner:
                        with lock_print:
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
    resultados_thread = []
    lock_resultados_thread = t.Lock()
    for port in range(1, 1000):
        fila.put((ip, port))
    for worker in range(50):
        thread2 = t.Thread(target=testar_porta, args=(fila, resultados_thread, lock_resultados_thread))
        thread2.start()
        threads.append(thread2)
    for end in range(10):
        fila.put(None)
    for thread2 in threads:
        thread2.join()
    resultados_thread.sort(key=lambda item: item[1])

    for ip, port, servico, status in resultados_thread:
        print(f"{ip:<15} | {port:<5} | {servico:<12} | {status}")

escanear_porta()