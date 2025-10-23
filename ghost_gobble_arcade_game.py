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
    if(power_pellet_active == True and touching_ghost == True):
        return True
    elif(power_pellet_active == True and touching_ghost == False):
        return False
    elif(power_pellet_active == False and touching_ghost == True):
        return False
    elif(power_pellet_active == False and touching_ghost == False):
        return True
    

print(eat_ghost(False, False))

