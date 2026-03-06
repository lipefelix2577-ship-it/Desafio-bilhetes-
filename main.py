'''
🧠 Atvidade Prática - Sistema de bilhete único 🚌 | Dia 05/03

 

🎯 Objetivo da Atividade
Praticar dicionário + funções + menu em loop (mesmo estilo do sistema do banco).

 

 
📋 Cenário
A empresa  TransParaty quer um sistema simples para simular um Bilhete Único.
O usuário cria seu bilhete e consegue recarregar, passar na catraca, ver saldo e ver histórico de uso (extrato).

 

 
📦 Regras do sistema
Tarifa fixa: R$ 4,40 por passagem
O bilhete começa com saldo 0
Se não tiver saldo suficiente para a tarifa, bloqueia a passagem
O sistema deve registrar no “extrato” as ações (recarregou, passou na catraca, tentativa sem saldo)
 
🧠 Estrutura obrigatória do dicionário
 

bilhete = {
  "nome": "Fulano",
  "cpf": "12345678900",
  "saldo": 0.0,
  "extrato": []
}
 
🔧 Arquivos e entrega no GitHub
Repositório: sistema-bilhete-unico
Arquivos:

main.py
funcoes.py
 
✅ Funções obrigatórias (funcoes.py)

 
1) cadastro_usuario()
Perguntar nome e cpf
Se o cpf tiver menos de 11 números, retornar 'cpf-invalido'
Se estiver OK, retornar o dicionário bilhete
 
2) menu_opcoes()
Deve mostrar:

1 - Recarregar bilhete
2 - Passar na catraca
3 - Ver saldo
4 - Ver extrato
5 - Encerrar sistema
 
3) recarregar(bilhete)
Perguntar o valor da recarga (ex: 20)
Somar no bilhete["saldo"]
Registrar no extrato: Recarga: +R$ XX.XX
Mostrar o novo saldo
 
4) passar_catraca(bilhete)
Cobrar a tarifa R$ 4,40
Se saldo >= 4.40:
Descontar do saldo
Registrar no extrato: Passagem: -R$ 4.40
Mostrar “Passagem liberada!”
Senão:
Registrar no extrato: Tentativa sem saldo
Mostrar “Saldo insuficiente!”
 
5) ver_saldo(bilhete)
Mostrar o saldo atual com print
 
6) mostrar_extrato(bilhete)
Mostrar todas as mensagens dentro de bilhete["extrato"]
Se estiver vazio, mostrar: “Sem movimentações.”
 
🧾 Estrutura do main.py

Cadastrar usuário
Se CPF inválido, encerrar
Se OK, entrar no loop do menu
Ler opção com input
Usar match case chamando as funções
 
💻 Exemplo de saída esperada (simplificado)
 

BEM VINDO AO BILHETE ÚNICO 🚌

1 - Recarregar bilhete
2 - Passar na catraca
3 - Ver saldo
4 - Ver extrato
5 - Encerrar

Qual opção você deseja? 1
Digite o valor da recarga: 20
Recarga realizada! Saldo: R$ 20.00

Qual opção você deseja? 2
Passagem liberada! Saldo: R$ 15.60
 
✅ Critérios para a atividade estar correta
Usar dicionário para guardar dados do bilhete
Separar funções em funcoes.py
Ter menu em loop no main.py
Atualizar saldo corretamente
Registrar e exibir extrato
Subir no GitHub
 

⭐ Bônus (opcional)

Criar uma função validar_valor(valor) para impedir recarga negativa
Se o usuário tentar recarregar com valor <= 0, mostrar “Valor inválido”


'''
from unittest import case
from funcoes import *


def cadastrar_usuario():    
    nome = input("Digite seu nome: ")
    cpf = input("Digite seu CPF: ")
    saldo = float(input("Digite seu saldo inicial: "))
    extrato = []    
    if len(cpf) != 11:
        print("CPF inválido. O CPF deve conter 11 dígitos.")
        return 'cpf_invalido'
    else:
        contato = {
            "nome": nome,
            "cpf": cpf,
            "saldo": saldo,
            "extrato": extrato
        }
        return contato

def menu_opcoes():
    print("\nMenu de opções:")
    print("1 - Recarregar bilhete")
    print("2 - Passar na catraca")
    print("3 - Ver saldo")
    print("4 - Ver extrato")
    print("5 - Encerrar")

while True: 
    cadastrar_usuario = cadastrar_usuario()
    if cadastrar_usuario == 'cpf_invalido':
        continue
    else:        break

while True:
    menu_opcoes()
    opcao = input("Qual opção você deseja? ")

    match opcao:
        case '1': recarregar(cadastrar_usuario)
        case '2': passar_catraca(cadastrar_usuario)
        case '3': ver_saldo(cadastrar_usuario)
        case '4': mostrar_extrato(cadastrar_usuario)
        case '5': 
            print("Encerrando o sistema. Obrigado por usar o Bilhete Único!")
            break
        case _: print("Opção inválida. Por favor, escolha uma opção válida.")
