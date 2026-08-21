bruto = [
    " JHONY DA SILVA ",
    " jhony.silva@Gmail.com ",
    " RUA DAS FLORES, NO 123  ",
    " 000.111.222-33  ",
    " JHONY.SILVA@EAPOTAL.ORG ",
    " AV.CENTRAL, No 450 "
]

dados_limpos = []

for dado in bruto:
    texto = dado.strip()
    if "@" in texto:
        texto = texto.lower()
    else:
        texto = texto.replace("No", "Numero")
        texto = texto.replace(".", "").replace("-", "")

    dados_limpos.append(texto)
  
print('==========================')
print('      BASE DE DADOS       ')
print('==========================')

for dado in dados_limpos:
  print('-', dado)
