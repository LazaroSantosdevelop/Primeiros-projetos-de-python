# Projeto 6 — Simulador de login
# Objetivo: simular a entrada de um usuário em um programa.
# Defina um usuário e uma senha fixos dentro do próprio código. Peça os dois dados ao usuário e informe se o acesso foi permitido ou negado.
# Depois, melhore o programa para diferenciar usuário incorreto de senha incorreta.
# Você vai testar: comparação de strings, and, or, condições encadeadas e organização da lógica.
# Este é apenas um exercício de lógica, não um sistema de autent
usuario_verdadeira = 'lazaroreidelas'
senha_verdadeira = '@lazarothecoder01'
while True:
    usuario_digitada = input('Digite o seu nome de usuario: ')
    senha_digitada = input('Digite a senha verdadeira: ')
    if usuario_digitada == usuario_verdadeira and senha_digitada != senha_verdadeira:
        print('Você errou a sua senha!!!')
    elif usuario_digitada != usuario_verdadeira and senha_verdadeira == senha_digitada:
        print('Usuario não encontrado!!!')
    elif usuario_digitada != usuario_verdadeira and senha_digitada != senha_verdadeira:
        print('O seu Usuario não foi encontrado')
    else:
        break
print('Parabéns,você foi logado com sucessor!!!')
