#listas: são coleções ordenadas, mutáveis e definidas com colchetes []
#podem conter elementos variados e permitem adcionar, remover ou alterar
progamadores = ['CBUM', 'RAamor Dino', 'Jorlan', 'Michael Jackson']
progamadores.append('Cariani') # adicionar ao final
progamadores[1] = 'Mike Sommerfeld'
print(progamadores)

#Tuplas: semelhantes a listas, MAS IMUTAVEIS, criadas com parênteses
meses = ('Janeiro', 'Fevereiro', 'Março')
print(meses[0])

# Dicionários; armazenam pares chave-valor
#são mutaveis e criados com chaves {}

clientes ={
    'cliente1': {'nome':'Crispim do milho', 'idade': 78, 'telefone': '33583457'}
    'cliente2': {'nome':'Xaolin matador de porco', 'idade': 14, 'telefone': '33586857'}
}
print(clientes['cliente2']['nome'])
#cliente = {'nome':'Crispim do milho', 'idade': 78, 'telefone': '33580657'}
#print(cliente['nome'])
#cliente['idade'] = 41
#print(cliente)