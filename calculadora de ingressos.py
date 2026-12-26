print(40 * "---")
print('CATALOGOS DE FILMES')
print(40 * "---")
print('Detona Ralph (+10)')
print('Sonic(livre para todas idades)')
print('Obsessão(+18)')
idade = int(input('Digite sua idade:'))
if idade <= 0:
    print("você precisa inserir uma idade valida")
    exit()
orcamento = float(input('QUal é o seu orçamento. R$:'))
filme = int(
    input('Digite um número de 1 a 3, representando cada um dos 3 filmes: '))
if filme < 1 or filme > 3:
    print('Você precisa inseir um numero correspondende a algum filme!!!')
    exit()
if idade >= 10 and filme == 1 or idade >= 1 and filme == 2 or idade >= 18 and filme == 3:
    apto = 'sim'
    print('Você pode assistir o filme')
else:
    apto = 'não'
    print('Você não pode assistir o filme!!!!!')
    exit()
if idade >= 18:
    preco = 30
    print('O ingresso custou R$ 30.00')
elif idade >= 16:
    preco = 27.50
    print('O ingresso custou R$ 27.50')
elif idade >= 13:
    preco = 25.50
    print('O ingresso custou 25.50')
else:
    preco = 22
    print('O ingresso custou 22.00')
if preco > orcamento:
    print('Infelizmente seu pagamento foi recusado, por falta de orçamento')
else:
    print('O seu pagamnto foi aceito')
    print('Tenha um otimo filme!!!')
