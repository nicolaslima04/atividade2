from pessoa import Pessoa
from conta_bancaria import ContaBancaria


pessoa = Pessoa('Nicolas Ferreira', '123.456.789-22', 'nicolas123@email.com', '4002-8922')


conta = ContaBancaria('1234', 'Corrente', '5678', '600', pessoa)

conta.exibir_dados_pessoais()
conta.exibir_dados_bancarios()
conta.exibir_saldo()
