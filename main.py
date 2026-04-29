import os
import time

def limpar():
    input("Enter para continuar >> ")
    os.system("cls")  # limpa o terminal

def menu():
    while True:  # loop principal do programa
        print()
        print("###Gerenciamento de Jogadores e Times###")
        print()
        print("Escolha uma opção: ")
        print("1 - Adicionar time ")
        print("2 - Remover time ")
        print("3 - Listar times ")
        print("4 - Adicionar jogador em um time ")
        print("5 - Remover jogador de um time ")
        print("6 - Listar jogadores de um time ")
        print("7 - Sair")
        
        opcao = input(">> ")
        
        if opcao == "1":
            nome_time = input("Digite o nome do time que deseja adicionar: ")
            print(f"{nome_time} adicionado com sucesso")
            adicionar_time(nome_time)
            limpar()
            
        elif opcao == "2":
            # usuário digita o índice (posição na lista)
            indice_time = int(input("Digite o índice do time a ser removido: "))
            remover_time(indice_time)
            
        elif opcao == "3":
            os.system("cls")
            listar_times(Tabela_times) 
            limpar()
            
        elif opcao == "4":
            indice_time = int(input("Digite o índice do time: "))
            nome_djogador = input("Agora o nome do jogador para adicionar: ")
            adicionar_jogador(indice_time, nome_djogador)
            limpar()
            
        elif opcao == "5":
            indice_dtime = int(input("Digite o indice do time: "))
            nomed_jogador = input("O nome do jogador para remover: ")
            remover_jogador(indice_dtime, nomed_jogador)
            limpar()
        
        elif opcao == "6":
            indice_time = int(input("Digite o índice do time para listar os jogadores:  "))
            listar_jogadores(indice_time)
            limpar()
            
        elif opcao == "7":
            print("Encerrando programa...")
            break
        
        else:
            print("Número inválido, Tente novamente.")


def adicionar_time(nome_time):
    # Cada time é um dicionário com nome + lista de jogadores
    time = {
        "nome": nome_time,
        "jogadores": [] 
    }
    Tabela_times.append(time)
    


def remover_time(indice):
    # Tabela_times é uma lista de dicionários
    # índice representa a posição do time na lista

    # valida se o índice existe para evitar erro
    if 0 <= indice < len(Tabela_times):
        
        # pop remove e retorna o item removido
        time_removido = Tabela_times.pop(indice)
        
        print(f"{time_removido['nome']} removido com sucesso")
        limpar()
    else:
        print(f"Índice não encontrado")


def listar_times(lista):
    # enumerate → retorna (indice, elemento)
    for indice, time in enumerate(lista):
        # time é um dicionário 
        nome = time['nome']
        qtd_jogadores = len(time['jogadores'])
        
        print(f"{indice} - {nome} - {qtd_jogadores}")
    
    
def adicionar_jogador(indice_time, nome_jogador):
    # Mesma forma de validação, porém de outra maneira
      if indice_time >= 0 and indice_time < len(Tabela_times):
        Tabela_times[indice_time]["jogadores"].append(nome_jogador) 
        print(f"jogador {nome_jogador}, adicionado com sucesso no time {Tabela_times[indice_time]['nome']}")
    
      else:
          print("Error!, Tente novamente!")


def remover_jogador(indice_time, nome_djogador):
    if indice_time >= 0 and indice_time < len(Tabela_times):
        time = Tabela_times[indice_time]
        if nome_djogador in time['jogadores']:
            time['jogadores'].remove(nome_djogador)
            print(f"Jogador {nome_djogador}, removido do time {time['nome']} com sucesso")
            
        else:
            print(f"jogador {nome_djogador}, não encontrado no time {time['nome']}")
    else:
        print("Índice de time não encontrado")


def listar_jogadores(indice_time):
    if 0 <= indice_time < len(Tabela_times):
        time = Tabela_times[indice_time]["jogadores"]
        for jogador in time:
            print(jogador)
    else:
        print("Índice não encontrado")
        

if __name__ == "__main__":
    # lista principal → guarda todos os times
    Tabela_times = []
    menu()