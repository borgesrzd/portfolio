import random

opcoes = ('pedra', 'papel', 'tesoura')
vitorias = 0
derrotas = 0
empates = 0
rodada = 0

while True:
    print('==================================')
    print('Jan-Jan-Ken じゃんけん (janken)!')
    print('==================================')
    print(f'Rodada: {rodada}')
    print('')
    print(
        f'Vitórias: {vitorias}\n'
        f'Derrotas: {derrotas}\n'
        f'Empates: {empates}'
    )
    print('==================================')
    entrada = (input(
    '1 - PEDRA\n'
    '2 - PAPEL\n'
    '3 - TESOURA\n'
    '0 - SAIR\n'
    'Faça a sua escolha: '))
    print('==================================')

    if entrada == '0':
        print('Você saiu.')
        break

    if entrada not in ('1', '2', '3'):
        print('Escolha uma opção válida!')
        continue

    escolha_jogador = opcoes[int(entrada) - 1]
    escolha_bot = random.choice(opcoes)

    print(f'Você: {escolha_jogador} | Adversário: {escolha_bot}')

    if escolha_jogador == escolha_bot:
        print('Empate!')
        empates = (empates + 1)
    elif (
        (escolha_jogador == 'papel' and escolha_bot == 'pedra')
        or (escolha_jogador == 'pedra' and escolha_bot == 'tesoura')
        or (escolha_jogador == 'tesoura' and escolha_bot == 'papel')
    ):
        print('Você ganhou!')
        vitorias = (vitorias + 1)
    else:
        print('Você perdeu...')
        derrotas = (derrotas + 1)

    print('==================================')
    entrada = input('Pressione Enter para continuar ou 0 para sair: ')
    if entrada == '0':
        print('Você saiu.')
        break
    else:
        rodada = (rodada + 1)
        continue
    