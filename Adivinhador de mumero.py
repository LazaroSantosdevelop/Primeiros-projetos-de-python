nome = input('Digite seu nome:')
tentativas = 1
from math import radians
import random
senha = random.randint(1, 10)
while True:
    senharespondida = int(input('Digite um numero de 1 a 10: '))
    if senharespondida == senha:
        print(f'parabéns, você acertou a senha em {tentativas} tentativas!')
        break
    elif senharespondida < senha:
        print('A sua senha é menor que o numero digitado!')
        tentativas += 1
    elif senharespondida > senha:
        print('A sua senha é maior que o numero digitado!')
        tentativas += 1
print(f'Obrigado por jogar esse simples jogo {nome}!, espero que tenha gostado!')
