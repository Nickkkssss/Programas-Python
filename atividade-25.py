"""
Vamos fazer um programa para registrar e analisar a quantidade de café consumido em um escritório:

Começamos registrando o nome de cada funcionário e sua respectiva condição, que pode alterar 
a quantidade de café ideal a ser tomado por dia.

Então, registramos toda vez que alguém tomou uma xícara de café, aconselhando se pode tomar mais, 
se já tomou o suficiente ou se tomou café demais.

Pessoas com Ansiedade, Insonia ou Gastrite podem tomar no máximo 1 xícara por dia, e a sua produtividade 
fica boa mesmo se não tomarem nenhuma xícara.

Alguém com Gestante, Hipertenso ou com Colesterol Alto pode tomar até 2 xícaras por dia, sendo aconselhável 
pelo menos 1 para aumentar a produtividade.

Outras pessoas podem tomar até 4 xícaras por dia, sendo aconselhável pelo menos 2 para aumentar a produtividade.
"""
from random import randint
cafeConsumido = []
funcionarios = []
condiçao = []
decisao = 1
while decisao != 0:
    decisao = int(input("Você quer 1- Adicionar um funcionario 0- Parar"))
    if decisao == 1:
        cadastroNome = input("Qual o nome do funcionario? ")
        funcionarios.append(cadastroNome)
        cadastroCondicao = input("Qual a condição dessa pessoa? ")
        condiçao.append(cadastroCondicao)
        cafeConsumido.append(0)
    elif decisao == 0:
        print ("Acabou o cadastro dos funcionarios, vamos começar o expediente")






expediente = True
while expediente == True:
    print (f"Trabalhadores: {funcionarios} \n Cafe consumido de cada: {cafeConsumido}")
    quemTomou = input("Quem vai tomar café? ")
    if quemTomou in funcionarios:
        for indice in range(len(funcionarios)):
            if quemTomou == funcionarios[indice]:
                cafeConsumido[indice] += 1
                if cafeConsumido[indice] == 1:
                    if condiçao[indice] == "Ansiedade" or condiçao[indice] == "Insonia" or condiçao[indice] == "Gastrite":
                        print ("O recomendado para essa pessoa é no maximo 1 café por dia, já pode parar de tomar café.")
                    elif condiçao[indice] == "Gestante" or condiçao[indice] == "Hipertenso" or condiçao[indice] == "Colesterol Alto":
                        print ("O maximo de café para essa pessoa é 2 xicaras por dia, mas é aconselhavel somente 1.")
                        print ("Você já tomou uma boa quantidade de café, mas pode tomar mais uma se quiser.")
                        
    else:
        print ("Pessoa invalida")

            

        