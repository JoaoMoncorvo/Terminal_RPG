from random import randint
import os
from time import sleep
import random

def Mago():
    working = True
    while working:
        os.system("cls")
        ataque_mago1 = [15]
        ataque_mago2 = [5, 10, 25]
        Vidagoblin = 20
        ataque_goblin = random.randint(5, 10)
        def TextoEscrito(x):
            for letra in x:
                print(letra, end='', flush=True)
                sleep(0.005)
        Vida = 30
        TextoEscrito(fr"""
    O mago, tem poderes unicos, com vida baixa porem ataques especias e dano alto.
            
    1 - Bola de fogo (Dano alto, Util para qualquer situacao. )
            
    2 - Chapeu Magico (Alto risco, alta recompensa... Use com sabedoria.)""")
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
        TextoEscrito('Sua Jornada comeca pelo denso Bosque dos Lamentos🌲, quando de Repente: ')
        sleep(1.4)
        os.system("cls")
        TextoEscrito("UM GOBLIN TE ATACA👹🟢! O que vai fazer?: ")
        sleep(1.5)
        os.system('cls')
        TextoEscrito(fr"""
        {nomeInput} - {Vida} HP
        
        Goblin👹🟢 - {Vidagoblin} HP
            

        1 - BOLA DE FOGO🔥 
        2 - CHAPEU MÁGICO🧙  

        """)
        while True:
            while True:
                try:
                    ataqueInput = int(input(""))
                except ValueError:
                    print('Escreva apenas 1 ou 2 ')
                if ataqueInput > 2 or ataqueInput < 1:
                    print('Escreva apenas 1 ou 2')
                else:
                    break
            if ataqueInput == 1:
                    os.system("cls")
                    Vidagoblin -= ataque_mago1[0]
                    Vida -= ataque_goblin
                    TextoEscrito(f"{nomeInput} Ataca com Bola de Fogo 🔥  e Causa {ataque_mago1[0]} de Dano!")
                    sleep(1.4)
                    os.system("cls")
                    if Vidagoblin <= 0:
                        os.system("cls")
                        TextoEscrito("O Inimigo foi Derrotado, Voce Ganhou 30 G e 100xp!")
                        sleep(1.4)
                        os.system('cls')
                        working = False
                        return 1
                        break
                    TextoEscrito(f"O Goblin 👹🟢 Ataca com sua daga e Causa {ataque_goblin} de Dano!")
                    ataque_goblin = random.randint(5, 10)
                    if Vida <= 0:
                        os.system("cls")
                        TextoEscrito(f'\033[31mO Aventureiro {nomeInput} Nao foi Pareo para as Artimanhas do Goblin\033[0m ')
                        sleep(1.4)
                        return 2
                        break
                    sleep(1.4)  
                    os.system("cls")
                    TextoEscrito(fr"""
        {nomeInput} - {Vida} HP
        
        Goblin👹🟢 - {Vidagoblin} HP
            

        1 - BOLA DE FOGO🔥 
        2 - CHAPEU MÁGICO🧙  

        """)
            elif ataqueInput == 2:
                    sorteio = randint(0, 2)
                    os.system("cls")
                    if sorteio == 0:
                        os.system("cls")
                        Vidagoblin -= ataque_mago2[0]   
                        Vida -= ataque_goblin
                        TextoEscrito(f'{nomeInput} Vai ver um Item no seu Chapeu e quando tira... "UM COELHO???" Sai um Coelho de dentro da Cartola, com muita raiva!')
                        sleep(1.4)
                        os.system('cls')
                        TextoEscrito(f'{nomeInput} Vai ter que usar as Maos, e junto com o Coelho Atacam o Goblin e causam apenas 5 de Dano?')
                        sleep(1.4)
                        os.system('cls')
                        if Vidagoblin <= 0:
                            os.system("cls")
                            TextoEscrito("O Inimigo foi Derrotado, voce ganhou 30 G e 100xp!")
                            sleep(1.4)
                            os.system('cls')
                            return 1
                            working = False
                            break
                        TextoEscrito(f"O Goblin 👹🟢 Ataca com sua daga e Causa {ataque_goblin} de Dano!")
                        ataque_goblin = random.randint(5, 10)
                        if Vida <= 0:
                            os.system("cls")
                            TextoEscrito(f'\033[31mO Aventureiro {nomeInput} Nao foi pareo para as Artimanhas do Goblin\033[0m ')
                            sleep(1.4)
                            return 2
                            break
                        sleep(1.4) 
                        os.system('cls')              
                    elif sorteio == 1:
                        Vidagoblin -= ataque_mago2[1]
                        Vida -= ataque_goblin 
                        TextoEscrito(f"{nomeInput} Vai ver um Item no seu Chapeu e quando tira...UM EXERCITO DE ESQUELETOS!")
                        sleep(1.4)
                        os.system('cls')
                        TextoEscrito(f"{nomeInput} Com seu Exercito Vai pra Cima do Goblin e causa 10 de Dano.")
                        sleep(1.4)
                        os.system('cls')
                        if Vidagoblin <= 0:
                            os.system("cls")
                            TextoEscrito("O Inimigo foi Derrotado, Voce Ganhou 30 G e 100xp!")
                            sleep(1.4)
                            os.system('cls')
                            return 1
                            working = False
                            break
                        TextoEscrito(f"O Goblin 👹🟢 ataca com sua daga e Causa {ataque_goblin} de Dano!")
                        ataque_goblin = random.randint(5, 10)
                        if Vida <= 0:
                            os.system("cls")
                            TextoEscrito(f'\033[31mO Aventureiro {nomeInput} Nao foi pareo para as Artimanhas do Goblin\033[0m ')
                            sleep(1.4)
                            return 2
                            break
                            sleep(1.4)
                        
                    elif sorteio == 2:
                        Vidagoblin -= ataque_mago2[2]
                        Vida -= ataque_goblin
                        TextoEscrito(f"{nomeInput} Vai ver um Item no seu Chapeu e quando tira...UMA PEDRA GIGANTE?!")
                        sleep(1.4)
                        os.system('cls')
                        TextoEscrito(f"De alguma forma misteriosa, {nomeInput} Tira uma Pedra Gigante de seu Chapeu e a Joga com toda Forca, causando 25 DE DANO!")
                        sleep(1.4)
                        os.system('cls')
                        if Vidagoblin <= 0:
                            os.system("cls")
                            TextoEscrito("O Inimigo foi Derrotado, Voce Ganhou 30 G e 100xp!")
                            sleep(1.4)
                            os.system('cls')
                            return 1
                            working = False
                            break
                        TextoEscrito(f"O Goblin 👹🟢 Ataca com sua daga e Causa {ataque_goblin} de Dano!")
                        ataque_goblin = random.randint(5, 10)
                        if Vida <= 0:
                            os.system("cls")
                            TextoEscrito(f'\033[31mO Aventureiro {nomeInput} Nao foi pareo para as Artimanhas do Goblin\033[0m ')
                            sleep(1.4)
                            return 2
                            break
                        sleep(1.4)
                    os.system('cls')
                    TextoEscrito(fr"""
        {nomeInput} - {Vida} HP
        
        Goblin👹🟢 - {Vidagoblin} HP
            

        1 - BOLA DE FOGO🔥 
        2 - CHAPEU MÁGICO🧙  

        """)