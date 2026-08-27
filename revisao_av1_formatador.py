def formatar_citacao(nome_completo):
  partes = nome_completo.split()
  sobrenome = partes[-1].upper()
  primeiro_nome = "".join(partes[0])
  return sobrenome + '', '' + primeiro_nome

resultado1 = formatar_citacao('Jhony Mascarenhas Silva')
print(resultado1)

def gerar_codigo(ano, cpf):
    cpf = cpf.strip()
    tres_primeiros_digitos = cpf[:3]
    return f"ALU-{ano}-{tres_primeiros_digitos}"


autor = "Carlos Eduardo Andrade"
citacao_formatada = formatar_citacao(autor)
print("Citação Bibliográfica:", citacao_formatada)

matricula = gerar_codigo("2026", "456.789.123-00")
print("Matrícula Gerada :", matricula)
