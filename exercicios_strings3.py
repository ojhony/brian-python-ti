#Padronização de Nome e E-mail

nome = input('Qual seu nome: ').upper().strip()
email = input('Qual eo seu E-mail: ').lower().strip()

print(f'Nome higienizado: {nome}')
print(f'E-mail higienizado: {email}')



#Limpeza de Documentos (CPF e Telefone)

cpf = input('Coloque nesse formato (123.456.789-00): ').strip().replace('-','.',)
telefone = ('Coloque nesse formato (XX)XXXXX-XXXX: ').strip().replace('()','-')

print(f'CPF limpo: {cpf}')
print(f'Telefone limpo: {telefone}')



#Padronização de SKU / Código de Estoque
codeestoque = ' prod-1024-br-sp '
codigo = codeestoque.strip().upper().replace("-", "_")

print(codigo)
