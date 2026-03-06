def cadastro_usuario():
    nome = input('Digite seu nome completo: ')
    cpf = input('Digite seu cpf completo (APENAS NÚMEROS): ').strip()
    

    if len(cpf) !=11:
        print('O seu CPF está inválido! Retorne e tente novamente')
        return('cpf-inválido')
    
    else:
        bilhete = {
            "nome": nome,
            "cpf": cpf,
            "saldo": 0,
            "extrato": []
        }
        return bilhete
    
def menu_opcoes():

    print()
    print("1 - Recarregar bilhete")
    print("2 - Passar na catraca")
    print("3 - Ver saldo")
    print("4 - Ver extrato")
    print("5 - Encerrar sistema")

def recarregar(bilhete):
    recarga = int((input("Qual valor vc deseja recarregar: ")))
    
    bilhete['saldo'] += recarga
    bilhete['extrato'].append(f'Recarga de R${recarga:.2f} Realizada ')
    print(f'\nRecarga de R${recarga:.2f} Realizada ')


def passar_catraca(bilhete):
    if bilhete['saldo'] >= 4.40:
        bilhete['saldo'] -= 4.40
        bilhete['extrato'].append(f'Passagem: -R$ 4.40')
        print(f'Passagem: -R$ 4.40')
    else:
        bilhete['extrato'].append(f'Tentativa sem saldo')
        print('\nSaldo insuficiente')


def ver_saldo(bilhete):
    print(f'R${bilhete['saldo']:.2f}')

def mostrar_extrato(bilhete):

    if len( bilhete['extrato']) <= 0:
        print("\nSem movimentações.")
    else:
        for registro in bilhete['extrato']:
            print(registro)