# O que o gemini ajudou: Corrigir tupla/lista, explicar o sum(), apontar a lógica para evitar ler dois números na mesma volta do loop e validar o raciocínio das validações.
par = []
impar = []
soma_total = 0
numero_digitado = 0
positivos = []
negativos = []
zero = 0
todos_numeros = []
numero = int(input('Me diga o seu primeiro numero: '))
maior = numero
menor = numero
numero_digitado += 1
soma_total += numero
todos_numeros.append(numero)
if numero > 0:
    positivos.append(numero)
elif numero == 0:
    zero += 1
else:
    negativos.append(numero)
    if numero % 2 == 0:
        par.append(numero)
    elif numero % 2 != 0:
        impar.append(numero)
while True:
    numero = int(input('Me diga outro numero'))
    todos_numeros.append(numero)
    if numero > maior:
        maior = numero
    elif numero < menor:
        menor = numero
        numero_digitado += 1
        soma_total += numero
        if numero > 0:
            positivos.append(numero)
        elif numero == 0:
            zero += 1
        else:
            negativos.append(numero)
    if numero_digitado > 4:
        break
    if numero % 2 == 0:
        par.append(numero)
    elif numero % 2 != 0:
        impar.append(numero)
média = soma_total / 5
print(40 * '---')
print(20 * ' ', 'RESULTADOS')
print(40 * "---")
print(f'Os numeros digitados foi: {todos_numeros}')
print(f'A sua soma é {soma_total}')
print(f'A sua média total é: {média}')
print(f'O seu maior numero é: {maior}')
print(f'O seu menor numero foi: {menor}')
print(f'Os seus numeros pares são: {par}')
print(f'Os seus numeros impares são: {impar}')
if zero >= 1:
    print(f'ADICIONAL')
    print(f'Você digitou {zero} vezes o numero zero')
