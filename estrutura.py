#def nome_da_função(parametro1,parametro2):
#corpo da função
#código que será executado
#Return valor

#parametros padrão
#quando um argumento é fornecido

def saudacao(nome, mensagem="Olá"):
    return f'{mensagem}, {nome}'

print(saudacao("Maria"))
print(saudacao("João", "Oi"))