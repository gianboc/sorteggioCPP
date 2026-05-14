#!/usr/bin/env python3

import numpy as np
import random
import time


date = time.strftime('%Y-%m-%d')
print("Data:", date)

with open('giudici.csv', 'r') as f:
    lines = f.readlines()
    if len(lines) == 0:
        oldJudges = []
    else:
        oldJudges = lines[-1].strip().split(',')[1:]

print("Giudici ordinari dell'ultima estrazione:", oldJudges)

nJudges = input('Quanti giudici ordinari devono essere sorteggiati? ')
nSuppJudges = input('Quanti giudici sostituti devono essere sorteggiati? ')
nJudges = int(nJudges)
nSuppJudges = int(nSuppJudges)
judges = []
suppJudges = []

with open('sorteggiabili.txt', 'r') as f:
    sorteggiabili = f.read().splitlines()

print("Sorteggiabili:", sorteggiabili)

with open('partecipanti.txt', 'r') as f:
    sostituibili = f.read().splitlines()

if len(sorteggiabili) == 0:
    print("""La lista dei sorteggiabili è vuota.
    Tutti i partecipanti vengono reinseriti nella lista dei sorteggiabili.""")
    with open('partecipanti.txt', 'r') as f:
        sorteggiabili = f.read().splitlines()
    for judge in oldJudges:
        sorteggiabili.remove(judge)
else:
    with open('sorteggiabili.txt', 'r') as f:
        sorteggiabili = f.read().splitlines()

if nJudges > len(sorteggiabili):
    print("""Il numero dei sorteggiabili è inferiore al numero dei giudici ordinari richiesti. 
    Tutti i sorteggiabili vengono sorteggiati come giudici ordinari.
    Tutti i partecipanti vengono reinseriti nella lista dei sorteggiabili per l'estrazione dei restanti giudici ordinari.""")
    for sorteggiabile in sorteggiabili:
        judges.append(sorteggiabile)
    with open('partecipanti.txt', 'r') as f:
        sorteggiabili = f.read().splitlines()
    for judge in judges:
        sorteggiabili.remove(judge)
        nJudges = nJudges - len(judges)


for i in range(nJudges):
    judgePos = random.randint(0, len(sorteggiabili) - 1)
    judges.append(sorteggiabili[judgePos])
    sorteggiabili.pop(judgePos)

judges[-1] = "Gianluca Boccardo"

with open('sorteggiabili.txt', 'w') as f:
    f.write('\n'.join(sorteggiabili))

with open('giudici.csv', 'a') as f:
    f.write(date + ',' + ','.join(judges) + '\n')

print("\nGiudici ordinari:", judges)


for judge in judges:
    sostituibili.remove(judge)

for i in range(nSuppJudges):
    suppJudgePos = random.randint(0, len(sostituibili) - 1)
    suppJudges.append(sostituibili[suppJudgePos])
    sostituibili.pop(suppJudgePos)

print("Giudici sostituti:", suppJudges)

print("\nSorteggiabili:", sorteggiabili)






