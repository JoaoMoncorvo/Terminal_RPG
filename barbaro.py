from random import randint
import os
from time import sleep
import random
def Barbaro():
    working = True
    while working:
        os.system("cls")
        ataque_barb1 = 10
        ataque_barb2 = 5
        ataque_barb3 = 0
        Vidagoblin = 30
        ataque_goblin = random.randint(5, 10)
        def TextoEscrito(x):
            for letra in x:
                print(letra, end='', flush=True)
                sleep(0.005)
        Vida = 40
        TextoEscrito(fr"""
 O barbaro tem vida media e nao possui poderes, porem tem uma bravura incomparavel e compensa com sua forca bruta.

1 - Machado Executor (Dano medio, nada como um classico golpe de machado para finalizar seus inimigos)  

2 - Cabecada Viking (Dano baixo, com sua brutalidade, um ataque que desorienta o inimigo, o fazendo cambelear)

3 - Furia do Berserker (O barbaro ativa sua furia, fazendo com que o proximo ataque de MUITO dano!    """)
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
            

1 - MACHADO EXECUTOR🪓
        
2 - CABECADA VIKING🤯

3- FURIA BERSERKER😡


        """)
        cooldowns = {"cabecada": 0,"berserker": 0}
        berserker_ativo = False
        while True:
            while True:
                try:
                    ataqueInput = int(input(""))
                except ValueError:
                    print('Escreva apenas 1, 2 ou 3')
                if ataqueInput > 3 or ataqueInput < 1:
                    print('Escreva apenas 1, 2 ou 3')
                if ataqueInput == 2 and cooldowns["cabecada"] > 0:
                    TextoEscrito(f"Cabecada Viking em cooldown por{cooldowns['cabecada']}  rodada/s!")
                    sleep(1.4)
                    continue

                if ataqueInput == 3 and cooldowns["berserker"] > 0:
                    TextoEscrito(f"Furia Berserker em cooldown por{cooldowns['berserker']}  rodada/s!")
                    sleep(1.4)
                    continue
                
                else:
                    break
            if ataqueInput == 1:
                dano = ataque_barb1
                if berserker_ativo:
                    dano *= 2.5
                    berserker_ativo = False
                os.system("cls")
                Vidagoblin -= dano
                Vida -= ataque_goblin 
                TextoEscrito(f"{nomeInput} Machado Executor🪓  e Causa {dano} de Dano!")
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
                TextoEscrito(f"O Goblin 👹🟢 Ataca com sua daga e Causa {ataque_goblin} de Dano!")
                ataque_goblin = random.randint(5, 10)
                for skills in cooldowns:
                    if cooldowns[skills] > 0:
                        cooldowns[skills] -= 1
                if Vida <= 0:
                    os.system("cls")
                    TextoEscrito(f'\033[31mO Aventureiro {nomeInput} Nao foi pareo para as Artimanhas do Goblin\033[0m ')
                    sleep(1.4)
                    return 2
                sleep(1.4)  
                os.system("cls")
                TextoEscrito(fr"""
{nomeInput} - {Vida} HP
        
Goblin👹🟢 - {Vidagoblin} HP
            

1 - MACHADO EXECUTOR🪓
        
2 - CABECADA VIKING🤯

3- FURIA BERSERKER😡 

""")
            elif ataqueInput == 2:
                dano = ataque_barb2
                if berserker_ativo:
                    dano *= 2.5
                    berserker_ativo = False
                os.system("cls")
                Vidagoblin -= dano
                TextoEscrito(f'{nomeInput} Descarrega toda sua forca em uma Cabecada 🤯 de {dano} de dDano que TONTEIA o inimigo!')
                cooldowns["cabecada"] = 2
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
                TextoEscrito(f"O Goblin 👹🟢 esta muito desnorteado para Atacar!")
                sleep(1.4)
                for skills in cooldowns:
                    if cooldowns[skills] > 0:
                        cooldowns[skills] -= 1
                if Vida <= 0:
                    os.system("cls")
                    TextoEscrito(f'\033[31mO Aventureiro {nomeInput} Nao foi pareo para as Artimanhas do Goblin\033[0m ')
                    sleep(1.4)
                    return 2
                sleep(1.4) 
                os.system('cls')
                TextoEscrito(fr"""
{nomeInput} - {Vida} HP
        
Goblin👹🟢 - {Vidagoblin} HP
            

1 - MACHADO EXECUTOR🪓
        
2 - CABECADA VIKING🤯

3- FURIA BERSERKER😡 

""")
    

            elif ataqueInput == 3:
                os.system("cls")
                TextoEscrito(f'{nomeInput} Entra em FURIA BERSERKER😡! Seu proximo aAtaque dara MUITO MAIS DANO!')
                berserker_ativo = True
                cooldowns["berserker"] = 3
                Vida -= ataque_goblin 
                sleep(1.4)
                os.system('cls')
                TextoEscrito(f"O Goblin 👹🟢 Ataca com sua daga e Causa {ataque_goblin} de Dano!")
                ataque_goblin = random.randint(5, 10)
                for skills in cooldowns:
                    if cooldowns[skills] > 0:
                        cooldowns[skills] -= 1
                if Vida <= 0:
                    os.system("cls")
                    TextoEscrito(f'\033[31mO Aventureiro {nomeInput} Nao foi pareo para as Artimanhas do Goblin\033[0m ')
                    sleep(1.4)
                    return 2
                sleep(1.4)  
                os.system("cls") 
                TextoEscrito(fr"""
{nomeInput} - {Vida} HP
        
Goblin👹🟢 - {Vidagoblin} HP
            

1 - MACHADO EXECUTOR🪓
        
2 - CABECADA VIKING🤯

3- FURIA BERSERKER😡 

""")