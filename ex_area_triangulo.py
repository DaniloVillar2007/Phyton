def area_triangulo(base, altura):
    area = (base * altura) / 2
    return area

# Exemplo de uso:
base = float(input("Digite a base do triângulo: "))
altura = float(input("Digite a altura do triângulo: "))
print("A área do triângulo é:", area_triangulo(base, altura))