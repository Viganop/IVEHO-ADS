#1- Elabore um programa que tenha como entrada três notas de um aluno e mostra na tela sua média

n1=float(input('Escreva sua primeira nota: '))
n2=float(input('Escreva sua segunda nota: '))
n3=float(input('Escreva sua terceira nota: '))
media = (n1+n2+n3) /2

print ('Sua media foi: ',media)


#------------------------------------------------

#2 - Elabore um programa que tenha como entrada o valor de um raio e mostre a área da circunferencia

RV = 15
PI = 3.14

res = RV * PI * 2

print ('Dado o valor do raio como {} a área da circunferencia é: {}'.format(RV,res))


#------------------------------------------------

#3 - Faça um programa que realize a concatenação de três strings digitadas pelo usuario..

print('Vamos montar uma frase com 3 palavras que você escrever!')
print('Vamos começar.')

s1= str(input('Digite sua primeira palavra: '))
s2= str(input('Digite sua segunda palavra: '))
s3= str(input('Digite sua terceira e ultima palavra: '))

print('Juntando as palavras ficou:',s1,s2,s3)


#------------------------------------------------

#4 - Elabore um programa que tenha como entrada um string e mostre na tela somente os caracteres das posições 1,5,e 6.

texto = str(input('Digite sua palavra com no minimo 6 caracteres: '))

print('Pegando sua palavra {} os caracteres das posições 1,5,e 6 são: {} , {} e {}'.format(texto, texto[0], texto[4], texto[5]))


#------------------------------------------------

#5 - Elabore um programa que receba a soma de duas listas já existentes.

lista1 = [1,2,3]
lista2 = [4,5,6]

soma = lista1 + lista2

print('A soma das listas é',soma)


