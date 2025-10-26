"""
Instruções

Neste exercício, você precisa implementar algumas regras de Pac-Man, o clássico jogo de 
arcade da década de 1980.

Você tem quatro regras para implementar, todas relacionadas aos estados do jogo.
"""

"""
Tarefa 1 Defina se Pac-Man come um fantasma

Defina a função eat_ghost() que recebe dois parâmetros (se Pac-Man tiver um projétil de 
energia ativo e se Pac-Man está tocando um fantasma) e retorna um valor booleano se Pac-Man 
for capaz de comer um fantasma. A função deve retornar True somente se Pac-Man tiver um 
projétil de energia ativo e estiver tocando um fantasma.
"""

def eat_ghost(power_pellet_active, touching_ghost):
    if power_pellet_active == True and touching_ghost == True:
        return True
    elif power_pellet_active == True and touching_ghost == False:
        return False
    elif power_pellet_active == False and touching_ghost == True:
        return False
    elif power_pellet_active == False and touching_ghost == False:
        return True
    

print(f'O resultado da função eat_gost é: {eat_ghost(False, False)}')

"""
Tarefa 2 Defina se Pac-Man pontuou

Defina a função score() que recebe dois parâmetros (se PAC-Man está tocando uma 
bolinha de energia e se Pac-Man está tocando um ponto) e retorna um valor booleano se 
Pac-Man marcou. A função deve retornar True se Pac-Man estiver tocando um bolinha de energia 
ou um ponto.
"""

def score(touching_power_pellet, touching_dot):
        return (touching_power_pellet or touching_dot)
    

print(f'O resultado da função score é: {score(False, False)}')

"""
Tarefa 3 Defina se Pac-Man perdeu

Defina a função lose() que recebe dois parâmetros (se Pac-Man tinha um power pellet ativo e se está 
tocando um ghost) e retorne um valor booleano se Pac-Man perdeu. A função deve retornar True se Pac-Man 
está tocando um fantasma e não tem um power pellet ativo.
"""

def lose(power_pellet_active, touching_ghost):
     if power_pellet_active == False and touching_ghost == True:
          return True
     else:
          return False

print(f'O resultado da função lose é: {lose(False, True)}')

"""
Tarefa 4 Defina se Pac-Man venceu

Defina a função win() que recebe três parâmetros (se Pac-Man comeu todos os pontos, se Pac-Man tem um 
power pellet ativo e se Pac-Man estiver tocando um ghost) e retorna um valor booleano se Pac-Man vencer. 
A função deve retornar True se Pac-Man comeu todos os pontos e não perdeu com base nos parâmetros 
definidos na tarefa 3.

"""

def win(has_eaten_all_dots, power_pellet_active, touching_ghost):
    if has_eaten_all_dots == True:
        if power_pellet_active == True and touching_ghost == True:
            return True
        elif power_pellet_active == False and touching_ghost == False:
             return True
        else:
            return False
    else:
        return False

print(f'O resultado da função win é: {win(True, False, False)}')



     


