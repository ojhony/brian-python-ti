#telefone
telefone = str(input('DIGITE SEU TELEFONE NO FORMATO (XX)XXXXX-XXXX: '))

ddd = telefone[1:3]
numero = telefone[4:]

print(f'DDD: {ddd}.strip()')
print(f'Número: {numero}')

#data
data = str(input('Digite sua data de nascimento DD/MM/AAAA: '))

dia = data[0:2]
mes = data[3:5]
ano = data[6:]

print(f'Dia {dia}')
print(f'Mês {mes}')
print(f'Ano {ano}')

#email
email = str(input('email (nome.sobrenome@escola.com): '))

print(f'óla {email[0:5].title()}')
print('@eaportal.org')
