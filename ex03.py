# Inicializa o contador de números pares
contador_pares = 0

# Solicita 5 números do usuário
for i in range(5):
    numero = int(input(f"Digite o {i+1}º número: "))
    
    # Verifica se o número é par (divisível por 2)
    if numero % 2 == 0:
        contador_pares += 1

# Exibe o resultado
print(f"Quantidade de números pares: {contador_pares}")