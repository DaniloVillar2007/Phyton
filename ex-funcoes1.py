#crie uma funcao chamada soma que receba dois numeros como parâmetros e retorne a
#soma deles. Depois, peça para o usuário digitar dois numeros, utilize a função 
#para somálos e imprima o resultado:

def soma():
    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))    
    
    return num1+ num2


resultado = soma()
print(f"A soma é: {resultado}")