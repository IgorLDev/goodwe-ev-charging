print("===================================")
print("   SIMULADOR DE RECARGA EV")
print("===================================\n")

nome = input("Digite o nome do usuário: ")

print("\nTipo de usuário:")
print("1 - Comum")
print("2 - Premium")

tipo = input("Escolha o tipo (1 ou 2): ")

while tipo not in ["1", "2"]:
    print("Opção inválida!")
    tipo = input("Digite 1 ou 2: ")

tempo = input("\nTempo de recarga em minutos: ")

while not tempo.isdigit() or int(tempo) <= 0:
    print("Digite um número válido!")
    tempo = input("Tempo de recarga em minutos: ")

tempo = int(tempo)

print("\nIniciando recarga...\n")

for i in range(1, tempo + 1):
    if i % 10 == 0:
        print(f"Carregando... {i} minutos")

print("\nRecarga finalizada!\n")

energia = tempo * 0.4

if tipo == "1":
    tarifa = 1.30
    tipo_nome = "Comum"
else:
    tarifa = 0.90
    tipo_nome = "Premium"

valor_total = energia * tarifa

print("===================================")
print("       RELATÓRIO DA SESSÃO")
print("===================================")

print(f"Usuário: {nome}")
print(f"Tipo: {tipo_nome}")
print(f"Tempo: {tempo} minutos")
print(f"Energia consumida: {energia:.2f} kWh")
print(f"Tarifa: R$ {tarifa:.2f} por kWh")
print(f"Valor total: R$ {valor_total:.2f}")

print("===================================")
print("Sessão encerrada com sucesso!")
