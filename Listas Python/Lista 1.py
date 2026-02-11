
#-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-

print('Exercício 1')

idade = int(input('Digite sua idade: '))

if idade >= 1 and idade <= 12:
    print('Você é uma criança.')
elif idade >= 13 and idade < 18: 
    print('Você é um adolecente.')
elif idade >= 19 and idade <= 59:
    print('Você é um adulto.')
elif idade >= 60:
    print('Você é um idoso.')
    
#-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-


print('Exercício 2')

horas = int(input('Quantas horas você trabalhou?: '))

if horas > 8:
    extras = horas - 8
    print('Você trabalhou 8 horas e {} horas extras.'.format(extras))

elif horas == 8:
    print('Você trabalhou 8 horas. Sem horas extras.')

else:
    print('Você trabalhou menos que o esperado, está despedido!.')


#-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-

print('Exercicio 3')
print('Escolha 3 valores inteiros!')

v1 = int(input('Digite o primeiro valor: '))
v2 = int(input('Digite o segundo valor: '))
v3 = int(input('Digite o terceiro valor: '))

numeros = [v1, v2, v3]
numeros.sort()
print('Em ordem crescente eles ficam:{}'.format(numeros))

#-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-

print('Exercicio 4')

valor = float(input('Qual foi o valor total da sua compra?: '))

d1 = valor - (valor * 0.10)
d2 = valor - (valor * 0.20)

if valor <= 100:
    print('Sem desconto para vc beta')
    
elif valor >= 101 and valor <= 300:
    print('Descontro 10% aplicado! Ficando o valor de:', d1, "Reais")
elif valor >= 300:
    print('Desconto de 20% aplicado! Ficando o valor de:', d2, 'Reais')

#=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=


print ('Exercicio 5')

dis = float(input('Quantos Kilometros foram percorridos: '))
cons = float(input('Qual é o Consumo médio do veículo (km por litro)?: '))
pres = float(input('Preço do combustível por litro (em reais): '))
orca = float(input('Orçamento máximo disponível para a viagem (em reais): '))

 
litros = dis / cons

valor_total = litros * pres

if valor_total <= orca:
             print('Viagem Autorizada.')

elif valor_total > orca:
    print('Viagem não autorizada. Orçamento insuficiente.')


#=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=

print('Exercicio 6')

nome = str(input('Informe seu nome: '))
idade = int(input('Informe sua idade: '))
academia = str(input('Informe sua formação academica (regular ou irregular: '))


if idade < 12:
    print('Acesso negado.')
    
elif idade >= 18:
    print('Acesso permitido')

elif idade <= 17 and academia == "regular":
    print('Acesso permitido')
else:
    print('Acesso negado')

#=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=

print('Exercicio 7')

nome = input('Nome do funcionário: '))
tarefas = int(input('Informe quantas tarefas concluidas no mês você possui: '))
erros = int(input('Informe quantos erros registrados em suas tarefas você possui: '))
faltas = int(input('Informe sua quantidade de faltas no mês: '))

pontos_positivos = 0


# Produtividade

if tarefas >= 50:
    produtividade = "Alta"
    pontos_positivos += 1  
    
elif tarefas >= 30:
    produtividade = "Média"
    pontos_positivos += 1
else:
    produtividade = "Baixa"
    

# Qualidade

if erros <= 2:
    qualidade = "Excelente"
    pontos_positivos += 1 
elif erros <= 5:
    qualidade = "Boa"
    pontos_positivos += 1
else:
    qualidade = "Ruim"
    

# Assiduidade

if faltas <= 1:
    assiduidade = "Boa"
    pontos_positivos += 1 
elif faltas <= 3:
    assiduidade = "Regular"
    pontos_positivos += 1
else:
    assiduidade = "Ruim"

# Classificação Final
print(f"\nResumo para {nome}:")
print(f"Produtividade: {produtividade} | Qualidade: {qualidade} | Assiduidade: {assiduidade}")

# Regra do DESTAQUE
if produtividade == "Alta" and (qualidade == "Excelente" or qualidade == "Boa") and assiduidade == "Boa":
    print("Classificação: DESTAQUE")

# Regra do ADEQUADO (Pelo menos 2 critérios positivos)
elif pontos_positivos >= 2:
    print("Classificação: ADEQUADO")

else:
    print("Classificação: INSATISFATÓRIO")

#=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=




    
