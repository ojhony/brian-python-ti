#EXERCÍCIO 1: CAIXA DE SUPERMERCADO (ACUMULADOR)
total = 0.0

produtos = int(input('Quantos produtos?: '))

for i in range(1, produtos+1):
  preço = float(input(f'Valor do produto {i}: '))
  total += preço

média = total / produtos

print('Total da conta R${:.2f}'.format(total))
print('Média da conta R${:.2f}'.format(média))

#EXERCÍCIO 2: TABELA DE PARCELAMENTO (E-COMMERCE)
valor_fixo = 1200.00

print('='*42)
print('TABELA DE PARCELAMENTO - COMPRA  R$1200.00')
print('='*42)

for parcela in range(1, 11):
  valor = valor_fixo / parcela
  print(f'{parcela}x de R${valor:.2f}')
print('='*42)


#EXERCÍCIO 3: MONITOR DE CONSUMO DE ENERGIA (ANÁLISE DE DADOS)
consumo_total = 0
alerta = 0

for i in range(1, 8):
  consumo = int(input(f'Qual o consumo do dia {i}: '))
  consumo_total += consumo
  
  if consumo >= 20:
    alerta += 1
    
print(f'Consumo total da semana {consumo_total}kWh')
print(f'Dias que foram acima de 20 kWh: {alerta} \n   (alerta de alto consumo)')


#EXERCÍCIO 4: DESAFIO DE CONTAGEM REGRESSIVA (SISTEMA DE SEGURANÇA)
from time import sleep
print('===CONTAGEM REGRESSIVA PARA O ENCERRAMENTO===')
for i in range(15, 0, -1):
  sleep(1)
  print(i)

print('===ENCERRANDO===')
