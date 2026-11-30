from random import randint
agenda = []
pontos = 0
def mostrar(turno, pontos, agenda):
    print(f"Turno {turno} | Pontos: {pontos} | Agenda: {agenda}")
for turno in range(1, 11):
    mostrar(turno, pontos, agenda)
    decisao = int(input("1-Agendar\n  2-Urgente\n  3-Realizar\n  4-Cancelar\n Qual você escolhe? "))
    if decisao == 1:
        agenda.append(input("\nAtividade: "))
    elif decisao == 2:
        atividade = input("\nAtividade urgente: ")
        posicao = int(input(f"Escolha a posição (entre 0 e {len(agenda)}): "))
        while posicao >= len(agenda) or posicao < 0:
            print ("Posição não aceita")
            posicao = int(input(f"Tente novamente. Escolha a posição (entre 0 e {len(agenda)}): "))
        agenda.insert(posicao, atividade)
    elif decisao == 3:
        ChanceImprevisto = randint(1,10)
        if len(agenda) == 0:
            print("\nNão tem nenhuma atividade para realizar")
        elif ChanceImprevisto < 3:
            print ("\nHouve um imprevisto e Makoto não conseguiu realizar a atividade")
        else:
            ganho = randint(1, 5)
            pontos += ganho
            atividadeRealizada = agenda.pop()
            print(f"\nVocê fez a atividade {atividadeRealizada} com sucesso e ganhou {ganho} pontos")
    elif decisao == 4:
        if len(agenda) == 0:
            print ("\nNão há nada para cancelar")
        else:
            cancelado = agenda.pop()
            print (f"\nA atividade {cancelado} foi cancelada")
            substituta = input("Qual vai ser a atividade substituta? ")
            agenda.append(substituta)
if pontos >= 15:
    print("\nA SEES está preparada e venceu a Sombra!")
else:
    print("\nA equipe não estava pronta...")
print(f"\nAtividades não realizadas {agenda}.")
agenda.clear()