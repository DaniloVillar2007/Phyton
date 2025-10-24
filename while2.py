# Solicita ao usuário um número inteiro positivo N
N = int(input("Informe a quantidade de números: "))

# Inicializa a soma dos números
soma = 0

# Lê N números do usuário        
for i in range(N):
    numero = float(input(f"Digite o {i+1}º número: "))
    soma += numero

# Calcula a média
media = soma / N

# Exibe o resultado
print(f"A média aritmética dos números digitados é: {media}")

#float para numero rael


