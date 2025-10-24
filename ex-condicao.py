dia = input("Digite o dia da semana.").strip().lower()

if dia == "Sábado" or dia == "sabado" or dia == "domingo":
    print("Fim de Semana!")
elif dia == "Segunda-feira" or dia == "Segunda":
    print("Início da semana.")
else:
    print("Dia Util")