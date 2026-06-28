import socket as s
import threading as t
from queue import Queue 
import argparse 

parser = argparse.ArgumentParser(
    description="Scanner de Portas TCP em Python"
)
parser.add_argument("alvo", help="Endereço de IP ou dominio do alvo a ser escaneado")
parser.add_argument("-p", "--ports", default="1-999", help=" Faixa de portas a serem escaneadas. Ex= 1-1000")
parser.add_argument("-t", "--threads", type=int, default=50, help="Quantidade de threads a serem utilizadas")
parser.add_argument("--timeout", type=float, default=0.3, help="Tempo limite por porta em SEGUNDOS")
parser.add_argument("--open-only", action="store_true", help="Exibir apenas portas abertas")
scan_group = parser.add_mutually_exclusive_group()
scan_group.add_argument(
    "-sT",
    action="store_true",
    help="TCP connect scan"
)
scan_group.add_argument(
    "-sS",
    action="store_true",
    help="TCP SYN scan (requer privilegios de root)"
)
args = parser.parse_args()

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

def testar_porta(fila, resultados_thread, lock_resultados_thread, timeout):
    while True:
        tarefa = fila.get()
        if tarefa is None:
            break
        ss = s.socket(s.AF_INET, s.SOCK_STREAM)
        ss.settimeout(timeout)
        ip, port = tarefa 
        try:
            resultado = ss.connect_ex((ip, port))
            servico = servicos.get(port, "Desconhecido")
            if resultado == 0:
                status = "ABERTA"
            elif timeout == 10060:
                status = "FILTERED"
            else:
                status = "FECHADA"
            with lock_resultados_thread:
               resultados_thread.append((ip, port, servico, status))
            if resultado == 0:
                try:
                    banner = ss.recv(1024) 
                    if banner:
                        with lock_print:
                            print(f"-> {banner.decode(errors='ignore').strip()}")
                except:
                    pass
        except:
            pass
        finally:
            ss.close()

def escanear_porta():
    alvo = args.alvo
    try:
        ip = s.gethostbyname(alvo)
    except Exception as error:
        print(f"Nao foi possivel resolver o host: {error}")
        return
    print(f"Alvo: {alvo} {ip}")
    print(f"Portas: {args.ports}")
    print("-"*50)
    print(f"{'IP':<15} | {'PORT':<5} | {'SERVICE':<12} | {'STATUS'}")
    print("-"*50)
    threads = []
    resultados_thread = []
    lock_resultados_thread = t.Lock()
    thread_amount = args.threads
    if args.sS:
        print("\nSYN SCAN ainda nao foi implementado nesse script, use -sT por enquanto")
        return
    if "-" in args.ports:
        porta_inicio, porta_fim = args.ports.split("-")
        porta_inicio = int(porta_inicio)
        porta_fim = int(porta_fim)
    else:
        porta_inicio = int(args.ports)
        porta_fim = int(args.ports)
    for port in range(porta_inicio, porta_fim +1):
        fila.put((ip, port))
    for worker in range(thread_amount):
        thread2 = t.Thread(target=testar_porta, args=(fila, resultados_thread, lock_resultados_thread, args.timeout))
        thread2.start()
        threads.append(thread2)
    for end in range(thread_amount):
        fila.put(None)
    for thread2 in threads:
        thread2.join()
    resultados_thread.sort(key=lambda item: item[1])

    for ip, port, servico, status in resultados_thread:
        if args.open_only and status != "ABERTA":
            continue
        print(f"{ip:<15} | {port:<5} | {servico:<12} | {status}")
    

escanear_porta()