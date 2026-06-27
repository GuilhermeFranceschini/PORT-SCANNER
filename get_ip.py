import socket as s
host = input("Digite o host do site, ex: www.exemplo.com: ")
ip = s.gethostbyname(host)
print(f"O IP do site {host} é: {ip}")