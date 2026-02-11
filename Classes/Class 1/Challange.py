

tipo = input("Digite o tipo de instalação (R para residencial, C para comercial, I para industrial): ").upper()
kwh = float(input("Digite a quantidade de KWh consumidos: "))

#--------------------------------------------

if tipo == 'R':  # Residencial
    if kwh <= 500:
        preco = kwh * 0.40
    else:
        preco = kwh * 0.65
elif tipo == 'C':  # Comercial
    if kwh <= 1000:
        preco = kwh * 0.55
    else:
        preco = kwh * 0.60
elif tipo == 'I':  # Industrial
    if kwh <= 5000:
        preco = kwh * 0.55
    else:
        preco = kwh * 0.60
else:
    preco = None
    print("Tipo de instalação inválido!")

#--------------------------------------------
    
if preco is not None:
    print(f"O valor a pagar pela energia é: R${preco:.2f}")
