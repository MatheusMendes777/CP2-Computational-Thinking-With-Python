nome = input("Digite aqui o seu nome: ")

def fazer_pergunta(numero):
    while True:
        if numero == 1:
            resposta = input("Você telefonou para a vítima? (S ou N): ").upper();
            print("\n")
        elif numero == 2:
            resposta = input("Você esteve no local do crime? (S ou N): ").upper();
            print("\n")
        elif numero == 3:
            resposta = input("Você mora próximo a vítima? (S ou N): ").upper();
            print("\n")
        elif numero == 4:
            resposta = input("Você possuía alguma dívida com a vítima? (S ou N): ").upper();
            print("\n")
        elif numero == 5:
            resposta = input("Você já trabalhou com a vítima? (S ou N): ").upper();
            print("\n")
        else:
            resposta = 0;
            break

        resposta = resposta.upper()

        if resposta == "S" or resposta == "SIM":
            resposta = 1;
            return resposta
        elif resposta == "N" or resposta == "NÃO":
            resposta = 0;
            return resposta
        else:
            print("ATENÇÃO! Resposta inválida, digite novamente: \n")

def classificar_investigado(total):
    if total <= 1:
        return "foi considerado: INOCENTE."
    elif total == 2:
        return "foi considerado: SUSPEITO, portanto SERÁ INVESTIGADO."
    elif total == 3 or total == 4:
        return "foi considerado: envolvido, POSSÍVEL CÚMPLICE. ."
    else:
        return "foi considerado: MAIOR SUSPEITO DO CRIME."

print("\n Este é o sistema de INVESTIGAÇÃO \n");
print(f"Pessoa investigada --> {nome}");
print("Responda com atenção: \n");

total = 0
contador = 1

while contador <= 5:
    resposta = fazer_pergunta(contador);
    total = total + resposta;
    contador = contador + 1;

classificado = classificar_investigado(total)

print(f"Após analisar as respostas, o investigado {nome}, {classificado}")

# ===== FUNÇÃO PARA MOSTRAR MENU =====
def mostrar_menu():
    print("\n=== ENQUETE: SISTEMAS DE SERVIDOR ===")
    print("1 - Windows Server 2022")
    print("2 - Ubuntu Server")
    print("3 - Red Hat Enterprise Linux (RHEL)")
    print("4 - Debian Server")  # personalizado pelo grupo
    print("0 - Encerrar votação")


# ===== FUNÇÃO PARA VALIDAR VOTO =====
def validar_voto(voto):
    if voto >= 0 and voto <= 4:
        return True
    else:
        return False


# ===== FUNÇÃO PARA CALCULAR PERCENTUAL =====
def calcular_percentual(votos, total):
    if total == 0:
        return 0
    return (votos * 100) / total


# ===== FUNÇÃO PARA MOSTRAR RESULTADO =====
def mostrar_resultado(nome, votos, total):
    percentual = calcular_percentual(votos, total)
    print(nome, "- Votos:", votos, "- Percentual: %.2f%%" % percentual)


# ===== FUNÇÃO PARA ANALISAR VENCEDOR =====
def analisar_vencedor(v1, v2, v3, v4):
    total = v1 + v2 + v3 + v4

    if total == 0:
        print("Nenhum voto foi registrado.")
        return

    # descobrir maior
    maior = v1
    if v2 > maior:
        maior = v2
    if v3 > maior:
        maior = v3
    if v4 > maior:
        maior = v4

    # verificar empate
    empate = 0
    if v1 == maior:
        empate += 1
    if v2 == maior:
        empate += 1
    if v3 == maior:
        empate += 1
    if v4 == maior:
        empate += 1

    if empate > 1:
        print("Houve empate entre os sistemas mais votados.")
    else:
        print("Existe um sistema vencedor.")

    # segundo lugar
    segundo = 0
    if v1 != maior and v1 > segundo:
        segundo = v1
    if v2 != maior and v2 > segundo:
        segundo = v2
    if v3 != maior and v3 > segundo:
        segundo = v3
    if v4 != maior and v4 > segundo:
        segundo = v4

    diferenca = maior - segundo
    percentual_diferenca = calcular_percentual(diferenca, total)

    if percentual_diferenca < 10:
        print("Resultado: disputa equilibrada.")
    else:
        print("Resultado: vantagem clara.")


# ===== PROGRAMA PRINCIPAL =====

votos1 = 0
votos2 = 0
votos3 = 0
votos4 = 0

while True:
    mostrar_menu()
    
    try:
        voto = int(input("Digite seu voto: "))
    except:
        print("Entrada inválida! Digite um número.")
        continue

    if not validar_voto(voto):
        print("Voto inválido! Tente novamente.")
        continue

    if voto == 0:
        break
    elif voto == 1:
        votos1 += 1
    elif voto == 2:
        votos2 += 1
    elif voto == 3:
        votos3 += 1
    elif voto == 4:
        votos4 += 1


total_votos = votos1 + votos2 + votos3 + votos4

print("\n=== RESULTADO FINAL ===\n")

mostrar_resultado("Windows Server 2022", votos1, total_votos)
mostrar_resultado("Ubuntu Server", votos2, total_votos)
mostrar_resultado("Red Hat Enterprise Linux", votos3, total_votos)
mostrar_resultado("Debian Server", votos4, total_votos)

print()
analisar_vencedor(votos1, votos2, votos3, votos4)