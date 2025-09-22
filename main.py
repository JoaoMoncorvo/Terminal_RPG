from random import randint
import os
from time import sleep
import random
from mago import Mago
from cavaleiro import Cavaleiro
from barbaro import Barbaro




os.system("cls")
print('BEM VINDO AO TERMINALRPG, ONDE VOCE FAZ A SUA PROPRIA HISTORIA COM APENAS UM CLIQUE!')
working = True
while working:
    print('')
    print('1 - Mago: vida baixa e ataques especias ')
    print('2 - Barbaro: vida média e ataque muito alto ')
    print('3 - Cavaleiro: muita vida e ataque medio ')
    print("")
    try:
        classe = int(input('escolha a sua classe: [1/2/3]: '))
    except ValueError:
        os.system("cls")
        print('Escreva apenas numeros')
        if classe > 3 or classe < 1:
            os.system("cls")
            print('DIGITE APENAS UMA DAS OPCOES ESCOLHIDAS 1, 2 OU 3 ')
            continue
        else:
            os.system("cls")
            break
    if classe == 1:
        mago = Mago()
        if mago == 2:
            os.system('cls')
            print('Boa tentativa nobre guerreiro, o mago e muito bom, o problema mesmo esta entre a cadeira e o monitor')
        else:
            os.system('cls')
            print("Voce mandou muito nessa run, lindos feiticos e magias! ")
            print(' ')
            print('Obrigado por jogar, em breve: novas atualizacoes, viloes e mecanicas <3')
            print(' ')
        while True:
            perguntaFinal = str(input('Deseja jogar mais uma vez??[S/N]: ')).upper().strip()
            if perguntaFinal == 'S':
                break
            elif perguntaFinal == 'N':
                print('obrigado por jogar nosso jogo =) ')
                working = False
                break
    elif classe == 2:
        barbaro = Barbaro()
        if barbaro == 2:
            os.system('cls')
            print('Boa tentativa nobre guerreiro, o barbaro e muito bom, o problema mesmo esta entre a cadeira e o monitor')
        else:
            os.system('cls')
            print("Voce mandou muito nessa run, lindas porradas e que barbaridade!  ")
            print(' ')
            print('Obrigado por jogar, em breve: novas atualizacoes, viloes e mecanicas <3')
        while True:
            perguntaFinal = str(input('Deseja jogar mais uma vez??[S/N]: ')).upper().strip()
            if perguntaFinal == 'S':
                break
            elif perguntaFinal == 'N':
                print('obrigado por jogar nosso jogo =) ')
                working = False
                break
    elif classe == 3:
        cavaleiro = Cavaleiro()
        if cavaleiro == 2:
            os.system('cls')
            print('Boa tentativa nobre guerreiro, o cavaleiro e muito bom, o problema mesmo esta entre a cadeira e o monitor')
        else:
            print("Voce mandou muito nessa run, realmente manteve a classe e a maestria de um cavaleiro!  ")
            print(' ')
            print('Obrigado por jogar, em breve: novas atualizacoes, viloes e mecanicas <3')
        while True:
            perguntaFinal = str(input('Deseja jogar mais uma vez??[S/N]: ')).upper().strip()
            if perguntaFinal == 'S':
                break
            elif perguntaFinal == 'N':
                print('obrigado por jogar nosso jogo =) ')
                working = False
                break
        