from random import randint
import os
from time import sleep
import random
def Cavaleiro():
    working = True
    while working:
        os.system("cls")
        ataque_cavaleiro1 = 8
        ataque_cavaleiro2 = 5
        Vidagoblin = 20
        ataque_goblin = random.randint(5, 10)
        cooldownCura = False
        def TextoEscrito(x):
            for letra in x:
                print(letra, end='', flush=True)
                sleep(0.005)
        Vida = 50
        TextoEscrito(fr"""
O cavaleiro tem uma armadura impenetravel e capacidades curativas, a custo de um pouco de ofensiva.


1 - DASH COM ESPADA (dano perfurante, com graciosidade, o cavaleiro desfere um golpe com capacidade de dar hemorragia aos inimigos)

2 - BALANCAR DO ESCUDO(dano baixo, o melhor ataque e a defesa, atacando e evitando parte do dano)

3 - POCAO DE CURA (Sempre preparado para o pior, o cavaleiro nunca esquece de uma cura na hora H)""")
        sleep(1.4)
        os.system("cls") 
        os.system("cls")
        TextoEscrito("Qual o Nome do seu Personagem?: ")
        nomeInput = str(input(''))
        os.system("cls")
        TextoEscrito(f'O bravo Aventureiro {nomeInput} Sai em sua jornada em busca de Tesouros, Batalhas Epicas e Glória!⚔️ ')
        sleep(1.4)
        os.system("cls")
        TextoEscrito('Seu Objetivo e bem simples: Achar o Tesouro protegido pelo Dragao Lendario: Kryndrak🐉 ')
        sleep(1.4)
        os.system("cls")
        TextoEscrito('Sua jornada comeca pelo denso Bosque dos lamentos🌲, quando de repente: ')
        sleep(1.4)
        os.system("cls")
        TextoEscrito("UM GOBLIN TE ATACA👹🟢! O que vai fazer?: ")
        sleep(1.5)
        os.system('cls')
        while True:
            while True:
                if cooldownCura == False:
                    TextoEscrito(fr"""
{nomeInput} - {Vida} HP
            
Goblin👹🟢 - {Vidagoblin} HP
                

1 - DASH COM ESPADA 💨🗡️

2 - BALANCAR DO ESCUDO 🛡️ 

3 - POCAO DE CURA 🧪❤️‍🩹
            """)
                    try:
                        ataqueInput = int(input(""))
                    except ValueError:
                        print('Escreva apenas 1, 2 ou 3 ')
                    if ataqueInput > 3 or ataqueInput < 1:
                        print('Escreva apenas 1, 2 ou 3')
                    else:
                        break
                elif cooldownCura == True:
                    TextoEscrito(fr"""
{nomeInput} - {Vida} HP
            
Goblin👹🟢 - {Vidagoblin} HP
                

1 - DASH COM ESPADA 💨🗡️

2 - BALANCAR DO ESCUDO 🛡️ 
            """)
                    try:
                        ataqueInput = int(input(""))
                    except ValueError:
                        print('Escreva apenas 1 ou 2 ')
                    if ataqueInput > 2 or ataqueInput < 1:
                        print('Escreva apenas 1 ou 2')
                    else:
                        break
            if ataqueInput == 1:
                    cooldownCura = False
                    os.system("cls")
                    Vidagoblin -= ataque_cavaleiro1
                    Vida -= ataque_goblin
                    TextoEscrito(f"{nomeInput} Ataca com o Dash Com Espada 🗡 e causa {ataque_cavaleiro1} de Dano!")
                    sleep(1.4)
                    os.system("cls")
                    if Vidagoblin <= 0:
                        os.system("cls")
                        TextoEscrito("O Inimigo foi Derrotado, Voce Ganhou 30 G e 100xp!")
                        sleep(1.4)
                        os.system('cls')
                        return 1
                        working = False
                        break
                    TextoEscrito(f"O Goblin 👹🟢 Ataca com sua Adaga e Causa {ataque_goblin} de Dano!")
                    ataque_goblin = random.randint(5, 10)
                    if Vida <= 0:
                        os.system("cls")
                        TextoEscrito(f'\033[31mO aventureiro {nomeInput} nao Foi pareo para as Artimanhas do Goblin\033[0m ')
                        sleep(1.4)
                        return 2
                        break
                    sleep(1.4)  
                    os.system("cls")
            elif ataqueInput == 2:
                    cooldownCura = False
                    os.system("cls")
                    Vidagoblin -= ataque_cavaleiro1
                    Vida -= ataque_goblin / 2
                    TextoEscrito(f"{nomeInput} ataca com o BALANCAR DO ESCUDO 🛡️ e causa {ataque_cavaleiro2} de dano! ")
                    sleep(1.4)
                    os.system("cls")
                    if Vidagoblin <= 0:
                        os.system("cls")
                        TextoEscrito("O inimigo foi derrotado, voce ganhou 30 G e 100xp!")
                        sleep(1.4)
                        os.system('cls')
                        return 1
                        working = False
                        break
                    TextoEscrito(f"O Goblin 👹🟢 Ataca com sua Adaga e Causa {ataque_goblin / 2} de Dano! Tendo Metade do Dano Absorvido pelo Escudo")
                    ataque_goblin = random.randint(5, 10)
                    if Vida <= 0:
                        os.system("cls")
                        TextoEscrito(f'\033[31mO aventureiro {nomeInput} nao Foi pareo para as Artimanhas do Goblin\033[0m ')
                        sleep(1.4)
                        return 2
                        break
                    sleep(1.4)  
                    os.system("cls")
            elif ataqueInput == 3:
                    cooldownCura = True
                    os.system("cls")
                    Vida -= ataque_goblin
                    Vida = Vida * 1.35
                    TextoEscrito(f"{nomeInput} Usa sua Pocao de Cura e Cura 15% de sua Vida, Agora so Podera Usar a Cura Denovo Depois de uma Rodada")
                    sleep(1.4)
                    os.system("cls")
                    TextoEscrito(f"O goblin 👹🟢 ataca com sua adaga e causa {ataque_goblin} de dano!")
                    ataque_goblin = random.randint(5, 10)
                    if Vida <= 0:
                        os.system("cls")
                        TextoEscrito(f'\033[31mO aventureiro {nomeInput} nao foi pareo para as artimanhas do goblin\033[0m ')
                        sleep(1.4)
                        return 2
                        break
                    sleep(1.4)  
                    os.system("cls")
