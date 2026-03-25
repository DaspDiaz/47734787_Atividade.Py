from os import system
from datetime import datetime

def calcular_montante(capital, taxa, meses):
    montante = capital * (1 + taxa / 100) ** meses
    return montante

def formatar_valor(valor):
    return f"R$ {valor:.2f}".replace(".", ",")

system("cls") #comando para limpar a tela do terminal

print("Tipos de investimento:")
print("1 - CDB")
print("2 - LCI")

try:#testes
    tipo_investimento = input("Digite o tipo de investimento: ")
    capital = float(input("Digite o capital inicial: "))
    taxa = float(input("Digite a taxa de juros mensal: "))
    meses = int(input("Digite a quantidade de meses: "))

    data_aplicacao = datetime.now()#pega a data atual do pc
    montante_final = calcular_montante(capital, taxa, meses)

    mes_vencimento = data_aplicacao.month + meses #pega o mês atual e soma com a quantidade de meses do investimento.
    ano_vencimento = data_aplicacao.year#comando para pegar ano atual

    while mes_vencimento > 12:#se o mes passar de 12, foi pra outro ano
        mes_vencimento = mes_vencimento - 12#diminui 12 meses para voltar ao número correto do mês.
        ano_vencimento = ano_vencimento + 1#aumenta 1 no ano, porque passou para o próximo ano.

    data_vencimento = datetime(ano_vencimento, mes_vencimento, data_aplicacao.day)

except ValueError:
    print("Erro: digite os dados corretamente.")

else:
    print("\nResumo do investimento")
    print("Tipo de investimento:", tipo_investimento)
    print("Capital inicial:", formatar_valor(capital))
    print("Taxa de juros:", taxa, "% ao mes")
    print("Prazo:", meses, "meses")
    print("Montante final:", formatar_valor(montante_final))
    print("Data da aplicacao:", data_aplicacao.strftime("%d/%m/%Y"))
    print("Data de vencimento:", data_vencimento.strftime("%d/%m/%Y"))

input("\nPressione Enter para continuar...")
