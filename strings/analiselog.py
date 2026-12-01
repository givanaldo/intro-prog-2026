# Analise de log de FALHAS
arquivo = open("log_acessos_1000_registros.txt", "r")
#print(arquivo.read())
falhas = []
usr_falha = set()
num_falha_usr = dict()

for linha in arquivo:
    if "FALHA" in linha:
        falhas.append(linha)
        ocorrencia = linha.split(" ")
        usuario = ocorrencia[3].split("=")
        usr_falha.add(usuario[1])
        if usuario[1] in num_falha_usr:
            num_falha_usr[usuario[1]] += 1
        else:
            num_falha_usr[usuario[1]] = 1

print(f"Total de falhas = {len(falhas)}")
print(*usr_falha)

for usr, falhas in num_falha_usr.items():
    if falhas > 10:
        print(f"{usr} => {falhas}")


#for usr, falhas in sorted(num_falha_usr.items(), key=lambda item: item[1], reverse=True):
#    print(f"{usr} => {falhas}")
