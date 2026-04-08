#este programa tem como objetivo calcular o lucro liquido de uma operação.

#lista que ira armazenar o historico do lucros dos itens digitados.
historico_lucro = []

print('-----SISTEMA DE CALCULO DE LUCRO LÍQUIDO-----')
print()

for c in range(3):
    #Pergunta ao usuario o nome do produto ou do serviço.
    nome_produto = input('Digite o nome do produto ou serviço:')

    #Perguntar qual o valor total da venda.
    valor_venda = float(input('Digite o valor total da venda: R$'))

    #Perguntar qual foi o custo total (impostos, taxas, custo operacional).
    total_impostos = float(input('Digite o valor total dos impostos: R$'))
    
    #Fazer o cálculo matemático simples: Lucro Líquido = Valor de Venda - Custo Total
    lucro_liquido = valor_venda - total_impostos
    historico_lucro.append(lucro_liquido)
    
    #Nesta atepa, iremos efetuar a verificação apos o calculo do lucro liquido, para verificar se o resultado final gerou lucro, ou prejuizo, ou ficou no meio termo.
    if lucro_liquido > 0:
        print('Parabéns! A operação foi lucrativa.')
        print(f'Relembrando o lucro final foi de R$ {lucro_liquido:.2f}.')
    elif lucro_liquido == 0:
        print('A operação ficou no empate.')
    else:
        print('Alerta: Essa operação resultou em prejuízo.')
        print(f'Relembrando o lucro final foi de R$ {lucro_liquido:.2f}.')
    print(f'A operação com o produto {nome_produto} gerou o lucro líquido de R$ {lucro_liquido:.2f}.')

#Fechamento do dia, calculando o lucro do dia, somando todos os itens armazenados na lista.
total = sum(historico_lucro)
media_dia = total / len(historico_lucro)


print()
print(f'Foram vendidos o total de {len(historico_lucro)} itens.')
print(f'O lucro total dos itens foi de {total:.2f} reais')
print(f'A media total do dia, foi de R${media_dia:.2f} reais')
print('Fim do Expediente, bom descanso!!!')




