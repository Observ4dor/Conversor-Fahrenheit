"""
Treinando fazer um conversor basico de Fahrenheit para Celsius 
e vice e versa
"""



opcao = input('Escolha um Conversor [C]elsius ou [F]ahrenheit: ')
if opcao.lower() == 'c':
    celsius = float(input('Digite a temperatura em Celsius: '))
    conversao = (celsius * 9/5) + 32
    print (f'A temperatura está a {celsius}º e foi convertida para {conversao}º Fahrenheit.')
elif opcao.lower() == 'f':
    fahrenheit = float(input('Digite a temperatura em Fahrenheit: '))
    conversao = (fahrenheit - 32) * 5/9
    print (f'A temperatura está em {fahrenheit}º fahrenheit e foi convertida para {conversao}º Celsius.')
else:
    print('opção invalida!')
