produto1 = float(input('Me diga o preço do primeiro produto: '))
produto2 = float(input('Me diga o preço do segundo produto: '))
produto3 = float(input('Me diga o preço do terceiro e ultimo produto: '))
print(
    f'O preço final da sua compra foi de: {produto1 + produto2 + produto3:.2f} reais')
print(f'A média por produto é {(produto1 + produto2 + produto3) / 3:.2f}')
print(
    f'Com o desconto de R$ 10.00 o preço final do seu produto é de: {produto1 + produto2 + produto3 - 10:.2f} reais')
