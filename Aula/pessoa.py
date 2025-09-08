class Pessoa:
    def __init__(self, nome, cpf, email, telefone):
        self.dados_pessoais = nome + ',' + cpf + ',' + email + ',' + telefone
        self.nome = nome
        self.cpf = cpf
        self.email = email
        self.telefone = telefone
    
    def exibir_dados_pessoais(self):
        print(f'Os dados pessoais são: {self.dados_pessoais}')
