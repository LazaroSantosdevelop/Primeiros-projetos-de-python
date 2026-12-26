nome = str(input('Digite o nome do aluno(a): '))
nota1 = float(input('Qual foi a sua primeira nota: '))
nota2 = float(input('Qual foi a sua segunda nota: '))
nota3 = float(input('Qual foi a sua terceira nota: '))
media = (nota1 + nota2 + nota3) / 3
print(f'A sua media foi {media:>2f}')
if media >= 7:
    print('Parabéns, você foi aprovado!')
elif media >= 6:
    print('Você está em reculperação!')
    print(f'Se dedique aos estudos!')
else:
    print('Infelizmente você foi reprovado!')
    print(f'Tente de novo no proximo ano!')
