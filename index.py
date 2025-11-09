import csv

print (""" 
=================================================
    Seja muito bem-vindo à Imobiliária RM!
=================================================

Aqui você encontrará o lar dos seus sonhos!

Temos um excelente portfólio de imóveis:
  * Casas aconchegantes
  * Apartamentos modernos 
  * Estúdios elegantes

Vamos encontrar a melhor opção para você?
=================================================
""")
"""Função para exportar o orçamento para um arquivo CSV"""
def exportar_csv(tipo, quartos, garagem, orcamento):
    parcela = orcamento / 12
    with open("orcamento_cliente.csv", mode="a", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow([tipo, quartos, garagem, f"R$ {orcamento:.2f}", f"12x de R$ {parcela:.2f}"])
    print("✅ Orçamento exportado para 'orcamento_cliente.csv' em downloads com sucesso!")

def casa(orcamento):
    quartos = input("Ótimo! Deseja um ou dois quartos? \n [1] 1 Quarto \n [2] 2 Quartos \n [3]Voltar ao menu anterior \n")

    if quartos == "1":
        garagem = input("Você deseja uma garagem? \n [1] Sim \n [2] Não \n [3] Voltar ao menu anterior \n")
        if garagem == "1":
            orcamento += 300
            print(f"Seu orçamento final para a casa de 1 quarto com vaga de garagem é de R$ {orcamento:.2f} mensais e o valor do contrato inicial de R$ 2.000,00. Com opção de parcela de até 5x")
        elif garagem == "2":
            print(f"Seu orçamento final para a casa de 1 quarto sem vaga de garagem é de R$ {orcamento:.2f} mensais e o valor do contrato inicial de R$ 2.000,00. Com opção de parcela de até 5x")
        
        salvar = input("Deseja exportar este orçamento para CSV? [1] Sim [2] Não\n")
        if salvar == "1":
            exportar_csv("Casa", "1 Quarto", "Sim" if garagem == "1" else "Não", orcamento)

    elif quartos == "2":
        garagem = input("Você deseja uma garagem? \n [1] Sim \n [2] Não \n [3] Voltar ao menu anterior \n")
        if garagem == "1":
            orcamento += 550
            print(f"Seu orçamento final para a casa de 2 quartos com vaga de garagem é de R$ {orcamento:.2f} mensais e o valor do contrato inicial de R$ 2.000,00. Com opção de parcela de até 5x")
        elif garagem == "2":
            orcamento += 250
            print(f"Seu orçamento final para a casa de 2 quartos sem vaga de garagem é de R$ {orcamento:.2f} mensais e o valor do contrato inicial de R$ 2.000,00. Com opção de parcela de até 5x")

        salvar = input("Deseja exportar este orçamento para CSV? [1] Sim [2] Não\n")
        if salvar == "1":
            exportar_csv("Casa", "2 Quartos", "Sim" if garagem == "1" else "Não", orcamento)

def ap(orcamento):
    quartos = input("Ótimo! Deseja um ou dois quartos? \n [1] 1 Quarto \n [2] 2 Quartos \n [3] Voltar ao menu anterior \n")

    if quartos == "1":
        crianca = input("Você tem crianças? \n [1] Sim \n [2] Não \n [3] Voltar ao menu anterior \n")
        
        # Aplica desconto de 5% se tiver filhos
        if crianca == "1":
            orcamento = orcamento * 0.95  # 5% de desconto

        garagem = input("Você deseja uma garagem? \n [1] Sim \n [2] Não \n [3] Voltar ao menu anterior \n")
        
        if garagem == "1":
            orcamento += 300
            print(f"Seu orçamento final para o apartamento de 1 quarto com vaga de garagem é de R$ {orcamento:.2f} mensais e o valor do contrato inicial de R$ 2.000,00. Com opção de parcela de até 12x")
        elif garagem == "2":
            print(f"Seu orçamento final para o apartamento de 1 quarto sem vaga de garagem é de R$ {orcamento:.2f} mensais e o valor do contrato inicial de R$ 2.000,00. Com opção de parcela de até 12x")
        else:
            print("Voltando ao menu anterior...")

        salvar = input("Deseja exportar este orçamento para CSV? [1] Sim [2] Não\n")
        if salvar == "1":
            exportar_csv("Apartamento", "1 Quarto", "Sim" if garagem == "1" else "Não", orcamento)

    elif quartos == "2":
        crianca = input("Você tem crianças? \n [1] Sim \n [2] Não \n [3] Voltar ao menu anterior \n")
        
        if crianca == "1":
            orcamento = orcamento * 0.95  # 5% de desconto
        
        garagem = input("Você deseja uma garagem? \n [1] Sim \n [2] Não \n [3] Voltar ao menu anterior \n")
        
        if garagem == "1":
            orcamento += 500
            print(f"Seu orçamento final para o apartamento de 2 quartos com vaga de garagem é de R$ {orcamento:.2f} mensais e o valor do contrato inicial de R$ 2.000,00. Com opção de parcela de até 12x")
        elif garagem == "2":
            orcamento += 250
            print(f"Seu orçamento final para o apartamento de 2 quartos sem vaga de garagem é de R$ {orcamento:.2f} mensais e o valor do contrato inicial de R$ 2.000,00. Com opção de parcela de até 12x")
        else:
            print("Voltando ao menu anterior...")

        salvar = input("Deseja exportar este orçamento para CSV? [1] Sim [2] Não\n")
        if salvar == "1":
            exportar_csv("Apartamento", "2 Quartos", "Sim" if garagem == "1" else "Não", orcamento)

    else:
        print("Voltando ao menu anterior...")

def estudio(orcamento):
    garagem = input("Você deseja uma garagem? \n [1] Sim \n [2] Não \n [3] Voltar ao menu anterior \n")
    if garagem == "1":
        garagem_qtd = input("Quantas vagas de garagem você deseja?\n")
        orcamento += 250 * int(garagem_qtd)
        print(f"Seu orçamento final para o estúdio com vaga de garagem é de R$ {orcamento:.2f} mensais e o valor do contrato inicial de R$ 2.000,00. Com opção de parcela de até 12x")
    elif garagem == "2":
        print(f"Seu orçamento final para o estúdio sem vaga de garagem é de R$ {orcamento:.2f} mensais e o valor do contrato inicial de R$ 2.000,00. Com opção de parcela de até 12x")
    elif garagem == "3":
        return escolha(input("Você tem interesse em qual tipo de moradia? \n [1] Casa \n [2] Apartamento \n [3] Estúdio \n" ))
    
    salvar = input("Deseja exportar este orçamento para CSV? [1] Sim [2] Não\n")
    if salvar == "1":
        exportar_csv("Estúdio", "Único", "Sim" if garagem == "1" else "Não", orcamento)

def escolha(escolha_moradia):
    if escolha_moradia == "1":
        orcamento = 900
        casa(orcamento)
    elif escolha_moradia == "2":
        orcamento = 700
        ap(orcamento)
    elif escolha_moradia == "3":
        orcamento = 1200
        estudio(orcamento)
    else:
        print("Opção inválida. Por favor, escolha entre as opções listadas.")
        return escolha(input("Digite novamente sua escolha: \n"))

escolha_moradia = input("Você tem interesse em qual tipo de moradia? \n [1] Casa \n [2] Apartamento \n [3] Estúdio \n" )
escolha(escolha_moradia)
