def calcular_media(nota_a, nota_b):
    media = (nota_a * 2 + nota_b * 3) / 5
    
    return media
#Exemplos de uso
nota_a = float(input("Digite a primeira nota (A): "))
nota_b = float(input("Digite a primeira nota (B): "))
print("A média ponderada é: ", calcular_media(nota_a, nota_b))