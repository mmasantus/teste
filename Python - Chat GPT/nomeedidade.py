#Esta etapa solicita ao usuário o nome e sua idade
nome_cliente = input('Digite o seu nome: ')
idade_cliente = input('Digite sua idade: ')

#como dentro do input a idade cliente é um str, e por se tratar de uma idade seria um int, usamos essa variavel para converter este valor em um número inteiro.
idade_numero = int(idade_cliente)

#essa etapa imprime o nome e a idade do Cliente na tela, conforme os dados foram digitados no ínicio do programa.

print(f'O cliente {nome_cliente} tem {idade_numero} anos.')