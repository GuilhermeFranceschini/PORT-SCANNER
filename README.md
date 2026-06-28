USO DO PROGRAMA:
python main.py <host exemplo: www.example.com> <-p / --ports Faixa de portas a serem escaneadas. Ex= 1-1000> <-t / --threads Quantidade de threads a serem utilizadas> <--timeout Tempo limite por porta em SEGUNDOS> <--open-only Exibir apenas portas abertas> <-sT TCP CONNECT scan>

exemplo de uso prático:

python main.py www.google.com -p 1-800 -t 50 --timeout 0.1 --open-only 

output do exemplo: 

Alvo: www.google.com 142.251.152.119
Portas: 1-800
--------------------------------------------------
IP              | PORT  | SERVICE      | STATUS
--------------------------------------------------
142.251.152.119 | 80    | HTTP         | ABERTA
142.251.152.119 | 443   | HTTPS        | ABERTA
