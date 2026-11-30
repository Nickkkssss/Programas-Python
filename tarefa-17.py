from random import randint
def jogoArcana():
    print ("Tente montar uma coleção de respeito com as cartas que irão aparecer!")
    cartas = ["Mago", "Sacerdotisa", "Imperatriz", "Imperador", "Tolo", "Enforcado", "Fortuna", "Amantes", "Carro"]
    colecao = []
    for encontro in range(1, len(cartas)):
        carta = cartas[randint(0, 8)]
        print(f"\nEncontro {encontro} | Carta: {carta} | Coleção: {colecao}")
        opcao = int(input("1-Guardar no final  2-Guardar no início  3-Recusar 4-Descartar: "))
        if opcao == 1:
            colecao.append(carta)
            print (f"\nVocê colocou a {carta} no final!")
            cartas.remove(carta)
        elif opcao == 2:
            colecao.insert(0, carta)
            print (f"\nVocê colocou a {carta} no inicio!")
            cartas.remove(carta)
        elif opcao == 3:
            print (f"Você recusou a {carta}")
        else:
            if len(colecao) > 0:
                print (f"{colecao}")
                posicaoDescarte = int(input("Qual carta da coleção você quer descartar? (coloque a posição) "))
                while posicaoDescarte < 0 or posicaoDescarte >= len(cartas):
                    print("Posição não aceita")
                    posicaoDescarte = int(input("Qual carta da coleção você quer descartar? (coloque a posição) "))
                cartaDescartada = colecao.pop(posicaoDescarte - 1)
                print (f"\nVocê não pegou a {carta} e a {cartaDescartada} foi removida da sua coleção")
            else:
                print ("\nVocê não pode descartar pois não tem nenhuma carta na sua coleção")
    print(f"\nColeção final: {colecao}")
    if len(colecao) >= 5:
        print("\nVocê venceu! fez uma coleção de respeito.")
    else:
        print("\nVocê perdeu! Terminou com poucas cartas.")
    colecao.clear()
    print(f"\nFim da noite. Coleção: {colecao}")
    
jogoArcana()