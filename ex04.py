# Inicializa os contadores
homens_maiores = 0
mulheres = 0

while True:
    idade = int(input("Digite a idade do aluno (ou um número negativo para encerrar): "))
    
    # Verifica se deve encerrar o programa
    if idade < 0:
        break
    
    sexo = input("Digite o sexo do aluno (M/F): ").strip().upper()
    
    # Conta os homens acima de 18
    if sexo == "M" and idade > 18:
        homens_maiores += 1
    # Conta as mulheres de qualquer idade
    elif sexo == "F":
        mulheres += 1

print(f"\nQuantidade de homens acima de 18 anos: {homens_maiores}")
print(f"Quantidade de mulheres: {mulheres}")