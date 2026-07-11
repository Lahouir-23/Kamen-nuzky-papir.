#napsat list z ktereho si hrac muze vybrat.
#zeptat se hrace co si chce vybrat.
#nechat pocitac vybrat nahodnou hodnotu.
#porovnat oba vystupy a vypsat vysledek srovnani.
#debugovani

import random

def volba_hrace():

    score = 0
    pc_score = 0
    win = 3
    volby = ['kamen', 'nuzky', 'papir']

    vyherni_kombinace = {'nuzky': 'papir',
                         'papir': 'kamen',
                         'kamen': 'nuzky', }

    while True:

        try:

            volba_hrac = str(input('Kamen, nuzky, papir?: ').strip().lower())
            volba_pocitac =  random.choice(volby)




            if vyherni_kombinace[volba_hrac] == volba_pocitac:
                score += 1
                print(f'{volba_hrac} vs {volba_pocitac}')
                print('you -> win')
                print(f'Hrač: {score}, Pocitac: {pc_score}')


            elif volba_hrac == volba_pocitac:
                    print(f'{volba_hrac} vs {volba_pocitac}')
                    print('its a draw')
                    print(f'Hrač: {score}, Pocitac: {pc_score}')




            else:
                    pc_score += 1
                    print(f'{volba_hrac} vs  {volba_pocitac}')
                    print(f'Hrač: {score}, Pocitac: {pc_score}')
                    print('you -> lost')

            if score == win:
                print('you -> win, hra konci!')
                break

            elif pc_score == win:
                print('you -> lose, hra konci!')
                break


        except KeyError:
            print('Error, špatny vstup. Zkus to znova!')



volba_hrace()