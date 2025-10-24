#as variáveis têm diferentes escopos (Visibilidade)
x = 10
#variável global
def funcao():
    #variável local
    y = 5
    print(f" Dentro da função - x:{x}, y: {y}")
    return y

y = funcao()
funcao()    #Saída: Dentroispon da função - x: 10, y: 5
#as variáveis y não está divel
print(f"Fora da função - x: {x}")  
print(f"y: {y}")
# Erro: nome y não está definido