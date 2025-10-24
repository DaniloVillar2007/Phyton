aluno = input("Digite o seu nome completo: ")
ano = int(input("Digite o ano atual: "))
curso = input("Digite o nome do curso: ")
matriculado_input = input("Você está matriculado? S/N")

#elif: Se
#else: senão
#matriculado = True if matriculado_input.lower() =="Sim"else False
if matriculado_input.lower() =="sim":
    matriculado = True
elif matriculado_input.lower() =="não" or matriculado_input.lower() == "não":
    matriculado = False
else:
    matriculado = False
    print("Resposta inválida para Matricula, não matriculado")
    
if matriculado:
    print(f"{aluno} está matriculado(a) no curso")
else:
    print(f"{aluno} não está matriculado(a) no curso")
    
    