# ==============================================================================
# PROVA PRÁTICA AV2 - 3º BIMESTRE
# ARQUIVO: av2_sistema_modular.py
# Nome do Aluno: Jhony Mascarenhas Da Silva
# Data: 17/09/2026
# Link do Repositório: https://github.com/ojhony/brian-python-ti/blob/main/av1_saneamento_dados.py
# ==============================================================================

dados_brutos = [
   "  carlos eduardo silva;desenvolvedor;11988887777  ",
   "  ana paula mendes;analista de rh;21977776666  ",
   "  roberto carlos oliveira;gerente de projetos;31966665555  "
]

def limpar_e_formatar_texto(texto):
   dados_format = texto.strip().upper()
   return dados_format


def extrair_codigo_ou_ddd(dado):
   dado = dado.strip()
   ddd = dado[0:2]
   return ddd


def processar_e_exibir_cadastros(lista_dados):
   total = 0

   for dado in lista_dados:
      partes = dado.split(";")

      nome = limpar_e_formatar_texto(partes[0])
      cargo = limpar_e_formatar_texto(partes[1])
      telefone = partes[2]

      ddd = extrair_codigo_ou_ddd(telefone)

      print(f"Nome: {nome} | Cargo: {cargo} | DDD: {ddd}")

      total += 1

   return total

def main():
   print("==================================================")
   print("     SISTEMA DE GESTÃO MODULARIZADO - AV2        ")
   print("==================================================\n")

   print("Iniciando o processamento dos dados...\n")

   total_processado = processar_e_exibir_cadastros(dados_brutos)

   print(f"\nTotal de registros processados: {total_processado}")

   print("\n==================================================")
   print("             PROCESSAMENTO CONCLUÍDO              ")
   print("==================================================")


# Execução do programa
if __name__ == "__main__":
   main()
