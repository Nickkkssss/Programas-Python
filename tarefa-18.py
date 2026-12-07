from random import randint
def exorcismo():
    jogar = "sim"
    while jogar == "sim":
        espiritos = ["Covinha", "Mogami", "Lábios Rasgados", "Homem do Saco", "Espírito do Banheiro"]
        poderEspiritos = [9, 11, 8, 7, 10]
        energia = 100
        chefe = False
        while len(espiritos) != 0 and energia >= 1:
            print(f"\nEspíritos: {espiritos}")
            #Começo luta
            posicao = int(input(f"\nQual posição quer atacar? (1 a {len(espiritos)}) "))
            if posicao <= len(espiritos):
                print (f"\nVocê está lutando contra {espiritos[posicao - 1]}")
                dano = randint(1, 20)
                if dano >= poderEspiritos[posicao - 1] and chefe == False:
                    eliminado = espiritos.pop(posicao - 1)
                    print(f"\nAtaque forte com {dano} de dano! O espirito {eliminado} foi exorcizado!")
                    energia -= 10
                elif dano >= 12 and chefe == True:
                    print ("\nVocê derrotou o Mestre Toichiro!")
                    espiritos.pop()
                elif dano < 12 and chefe == True:
                    escolha = input("\nO mestre Toichiro te derrotou, quer reiniciar o jogo? (sim/não) ")
                    if escolha == "sim":
                        exorcismo()
                    else:
                        break
                else:
                    energia -= 15
                    print(f"\nAtaque fraco, somente {dano} de dano! {espiritos [posicao - 1]} tinha {poderEspiritos[posicao - 1]} de poder!!")
            else:
                energia -= 10
                print("\nMob atacou o vazio!")
            #Final Luta
            #Colocar Toichiro
            if len(espiritos) == 0 and chefe == False:
                espiritos.insert(0, "Mestre Toichiro")
                chefe = True
                print("\nO Mestre Toichiro apareceu!")
            #Final da rodada
            print(f"\nEnergia do Mob: {energia}")

        if len(espiritos) == 0:
            print("\nVitória! A escola está livre!")
        else:
            print("\nDerrota! Mob ficou sem energia.")
        espiritos.clear()
        jogar = input("\nQuer recomeçar? (sim/não) ")
exorcismo()