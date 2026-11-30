"""
Importe a função random
Crie uma lista vazia com o seu progresso
Crie uma lista com os tipos de pedra
Crie uma lista com os tipos de movimento
Faça um loop onde você vai continuar tentando até subir 6 vezes
Dentro do loop, faça um print mostrando seu progresso
Guarde em uma variável uma pedra aleatória da lista de tipos de pedra
9)	Se a pedra for Agarrão:
I)	Se ele Esticar braços, guarde essa pedra no progresso dele e diga que ele avançou 
II)	Se ele Apressar a passagem, tire todo progresso dele e diga que caiu no chão
III)	Se ele escrever qualquer outra coisa, diga que seu movimento o sustenta mas não progride e que ele deve tentar uma pedra ao lado
10)	Se Romba:
I)	Se Movimento fluido, guarde
II)	Se Esticar braços, tire todo progresso 
III)	Se outra coisa, diga que não progride 
11)	Se Pinça:
I)	Se Esticar braços, guarde
II)	Se Descanso, tire todo progresso 
III)	Se outra coisa, diga que não progride
Vamos fazer um programa de escalada. Dica:
12)	Se Buraco:
I)	Se Apressar a passagem, guarde
II)	Se Movimento fluido, tire todo progresso 
III)	Se outra coisa, diga que não progride 
13)	Se Chaminé:
I)	Se Esticar Descanso, guarde
II)	Se Apressar a passagem, tire todo progresso 
III)	Se outra coisa, diga que não progride
14) Fora do loop, coloque um print informando que o jogador chegou até o fim da montanha!
"""
import random
progresso = []
pedras = ["Agarrão", "Romba", "Pinça", "Buraco", "Chaminé"]
movimentos = ["Esticar braços", "Descanço", "Movimento fluido","Apressar passagem"]
while len(progresso) < 6:
    print (f"\nVocê já subiu {len(progresso)} pedras!")
    numeroAleatorio = random.randint(0, 4)
    pedraAleatoria = pedras[numeroAleatorio]
    print ("1= Esticar Braços")
    print ("2= Descanso")
    print ("3= Movimento fluido")
    print ("4= Apressar passagem")
    escolha = input(f"Sua pedra é {pedraAleatoria}! Qual movimento você vai fazer (Coloque o numero): ") 
    if pedraAleatoria == "Agarrão":
        if escolha == "1":
            print ("Deu certo, você subiu!")
            progresso.append(pedraAleatoria)
        elif escolha == "4":
            print ("Movimento errado, você perdeu tudo!")
            progresso.clear()
        else:
            print ("Esse movimento não da certo! Tente outra pedra.")
    elif pedraAleatoria == "Romba":
        if escolha == "3":
            print ("Deu certo, você subiu!")
            progresso.append(pedraAleatoria)
        elif escolha == "1":
            print ("Movimento errado, você perdeu tudo!")
            progresso.clear()
        else:
            print ("Esse movimento não da certo! Tente outra pedra.")
    elif pedraAleatoria == "Pinça":
        if escolha == "1":
            print ("Deu certo, você subiu!")
            progresso.append(pedraAleatoria)
        elif escolha == "2":
            print ("Movimento errado, você perdeu tudo!")
            progresso.clear()
        else:
            print ("Esse movimento não da certo! Tente outra pedra.")
    elif pedraAleatoria == "Buraco":
        if escolha == "4":
            print ("Deu certo, você subiu!")
            progresso.append(pedraAleatoria)
        elif escolha == "3":
            print ("Movimento errado, você perdeu tudo!")
            progresso.clear()
        else:
            print ("Esse movimento não da certo! Tente outra pedra.")
    elif pedraAleatoria == "Chaminé":
        if escolha == "2":
            print ("Deu certo, você subiu!")
            progresso.append(pedraAleatoria)
        elif escolha == "4":
            print ("Movimento errado, você perdeu tudo!")
            progresso.clear()
        else:
            print ("Esse movimento não da certo! Tente outra pedra.")
print ("\nVocê conseguiu chegar no final da montanha!")
print (progresso)
    
