"""
Desafio: O Torneio de Agni Kai 🔥

Tema: Avatar: A Lenda de Aang

Contexto:
Para treinar antes da batalha final, Aang enfrenta uma fila de dobradores de fogo, um de cada vez. Os adversários começam alinhados na seguinte ordem: Zuko, 
Azula, Ty Lee, Mai e Zhao. Aang começa com 3 vidas.

Como o jogo funciona:

A cada rodada, Aang luta contra o primeiro da fila. O programa mostra o nome dele e pede que o jogador escolha um golpe: 1, 2 ou 3. 
O programa sorteia o golpe que o adversário vai tentar bloquear.
Se o golpe do jogador for diferente do bloqueado, Aang vence a luta e esse adversário sai da fila.
Se o golpe for igual ao bloqueado, Aang é derrotado na rodada: perde 1 vida e o adversário vai para o final da fila, para enfrentá-lo de novo mais tarde.
Reforços: em toda rodada, existe uma pequena chance (1 em 5) de a Nação do Fogo mandar um soldado extra. Quando isso acontece, o soldado fura a fila 
e passa a ser o primeiro, e o programa avisa o jogador.
Estado Avatar: se Aang vencer 3 lutas seguidas, os olhos dele brilham e todos os adversários restantes fogem de uma vez, deixando a fila vazia. 
A sequência de vitórias zera quando Aang perde uma vida.
No fim de cada rodada, o programa mostra quantas vidas Aang tem e quantos adversários ainda restam na fila.
O jogo termina quando a fila esvaziar ou quando as vidas de Aang acabarem. Mostre uma mensagem final de vitória ou de derrota, de acordo com o resultado.

Restrição de linhas: a solução deve ter cerca de 20 linhas de código.

Boa sorte! 🔥💧🌍💨
"""
from random import randint
fila = ["Zuko", "Azula", "Ty Lee", "Mai", "Zhao"]
vidas = 3
vitorias = 0

while len(fila) > 0 and vidas > 0:
    sorteio = randint(1, 5)
    if sorteio == 1:
        fila.insert(0, "Soldado extra")
        print("\nA Nação do Fogo mandou um soldado extra!")

    adversario = fila.pop(0)
    print(f"\nAang vai lutar contra {adversario}!")
    golpe = int(input("Escolha um golpe (1, 2 ou 3): "))
    bloqueado = randint(1, 3)
    print (f"{adversario} escolheu {bloqueado}!")

    if golpe != bloqueado:
        print("\nAang venceu a luta!")
        vitorias += 1
    else:
        print("\nAang foi bloqueado e perdeu uma vida!")
        vidas -= 1
        vitorias = 0
        fila.append(adversario)

    if vitorias == 3:
        print("\nEstado Avatar! Todos os adversários fugiram!")
        fila.clear()

    print(f"\nVidas: {vidas} / Adversários na fila: {len(fila)} / Vitorias Seguidas: {vitorias}")

if vidas > 0:
    print("\nAang venceu o torneio!")
else:
    print("\nAang foi derrotado...")