
"""
Zuko e Iroh precisam escapar de um navio da Nação do Fogo antes de serem descobertos. 
Durante a fuga, eles vão passando por diferentes cômodos do navio e precisam decidir rápido o que levar, 
já que não podem carregar peso demais.

O programa deve funcionar assim:

Crie uma lista vazia chamada bolsa para representar os itens que eles vão carregar na fuga.
Existe uma lista fixa com 5 itens possíveis de serem encontrados nos cômodos do navio, por exemplo: 
"Moedas de ouro", "Mapa da rota de fuga", "Chá de jasmim", "Adaga da família real", "Roupas de disfarce" 
(você pode escolher os nomes).
O jogo deve simular 5 cômodos do navio que eles atravessam durante a fuga. Use um for ou while para isso.
Em cada cômodo, sorteie aleatoriamente (usando random.randint) um item da lista fixa e mostre para o jogador qual item foi 
encontrado ali.
Depois de mostrar o item sorteado, pergunte ao jogador (com input()) se ele quer pegar o item ou ignorar:
Se ele digitar "pegar", o item deve ser adicionado à bolsa com append.
Se ele digitar "ignorar", nada acontece.
A bolsa só pode carregar no máximo 3 itens (senão o barulho da correria denuncia a fuga). Se o jogador tentar pegar um item com a 
bolsa já cheia, o programa deve avisar que não há mais espaço e não deve adicionar o item.
A qualquer momento, ao invés do nome de uma ação, o jogador pode digitar o comando especial "soltar" 
— nesse caso, o programa pergunta qual item ele quer soltar (para se mover mais rápido e não ser pego pelos guardas) 
e o remove da bolsa usando pop (pelo índice, usando index) ou removendo pelo valor.
Ao final dos 5 cômodos, o programa deve mostrar todos os itens que sobraram na bolsa de Zuko e Iroh.
Por fim, ao conseguirem escapar em segurança no bote salva-vidas, pergunte se o jogador quer esvaziar a bolsa 
(simulando que guardaram tudo escondido em outro lugar) usando clear, e mostre a bolsa vazia como confirmação da fuga concluída.

Requisitos técnicos:

Deve usar append, pop e clear obrigatoriamente.
Pode usar apenas os comandos que você já aprendeu (listados por você).
A solução deve ter entre 20 e 30 linhas de código.
"""
import random
bolsa = []
itens = ["Moedas de ouro", "Mapa da rota de fuga", "Chá de jasmim", "Adaga da familia real", "Roupas de disfarce"]
for comodo in range(5):
    print ("\nZuko e Iroh estão fugindo da nação do fogo e terão que passar por 5 salas para fugir sem serem pegos")
    encontro = random.randint(1, 5)
    itemEncontrado = itens[encontro - 1]
    print (f"\nEles encontraram {itemEncontrado}")
    acao = input("\nQuer ficar com o item? (Digite 'sim' ou 'não' ou 'soltar'): ")
    if acao == "sim":
        if len(bolsa) >= 3:
            print ("Não há mais espaço dentro da bolsa, não pode levar o item")
        else:
            bolsa.append(itemEncontrado)
            print (f"{itemEncontrado} foi para a bolsa")
    elif acao == "soltar":
        if len(bolsa) == 0:
            print("\n A bolsa está vazia, não tem nada para soltar")
        else:
            for posicao in range(len(bolsa)):
                print(f"{posicao} - {bolsa[posicao]}")
            numero = int(input("Digite o numero do item que quer soltar:"))
            if numero >= 0 and numero < len(bolsa):
                itemRemovido = bolsa.pop(numero)
                print (f"\nEles deixaram {itemRemovido} para trás")
            else:
                print ("Numero invalido")
    else:
        print ("Eles não pegaram o item")
print ("\nEles conseguiram escapar, esses foram os itens que ficaram na bolsa:")
print (bolsa)
esvaziar = input("Você quer esvaziar a bolsa? ('sim' ou 'não') ")
if esvaziar == "sim":
    bolsa.clear()
    print ("Bolsa esvaziada")
else:
    print ("Você não esvaziou")