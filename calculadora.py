def menu():
    print("Opa, Calculadora basica aqui facil pra tú!!!")
    print("escolha 1 para soma, 2 para subtração, 3 para multiplicação, 4 para divisão e 5 pra sair.")
    return input("escolha de 1 a 5: ")

def calcular_soma(num_1, num_2):
    return num_1 + num_2

def calcular_sub(num_1, num_2):
    return num_1 - num_2

def calcular_mult(num_1, num_2):
    return num_1 * num_2

def calcular_div(num_1, num_2):
    if num_2 == 0:
        return "Erro: Divisão por zero!"
    return num_1 / num_2

def main():
    while True:
        escolha = menu()
        
        if escolha == '5':
            print("Encerrando a calculadora...")
            break
            
        if escolha not in ['1', '2', '3', '4']:
            print("Opção inválida! Tente novamente.")
            continue
            
        try:
            num_1 = float(input("Digite o primeiro numero: "))
            num_2 = float(input("Digite o segundo numero: "))
            
            if escolha == '1':
                resultado = calcular_soma(num_1, num_2)
                print(f"A soma é: {resultado}")
            elif escolha == '2':
                resultado = calcular_sub(num_1, num_2)
                print(f"A subtração é: {resultado}")
            elif escolha == '3':
                resultado = calcular_mult(num_1, num_2)
                print(f"A multiplicação é: {resultado}")
            elif escolha == '4':
                resultado = calcular_div(num_1, num_2)
                print(f"A divisão é: {resultado}")
                
        except ValueError:
            print("Erro: Digite apenas números válidos!")

if __name__ == "__main__":
    main()