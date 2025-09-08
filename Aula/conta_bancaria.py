from pessoa import Pessoa

class ContaBancaria:
    def __init__(self, agencia, tipo, numero, saldo, pessoa:Pessoa):
        self.dados_bancarios = agencia + ',' + tipo + ',' + numero
        self.agencia = agencia
        self.tipo = tipo
        self.numero = numero
        self.saldo = saldo
        self.pessoa = pessoa
    
    def exibir_saldo(self):
        print(f'O saldo da conta é: {self.saldo}')
        
    def exibir_dados_bancarios(self):
        print(f'Esses são os dados da conta: {self.dados_bancarios}')
        
                
    def exibir_dados_pessoais(self):
       self.pessoa.exibir_dados_pessoais()
       
        
