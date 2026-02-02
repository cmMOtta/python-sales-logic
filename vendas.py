print("Bem-vindo ao Sistema de Vendas - Camila Fagundes")
valor_unit = float(input("Valor do produto: "))
qtd = int(input("Quantidade: "))
subtotal = valor_unit * qtd

if subtotal < 2500: desc = 0
elif subtotal < 6000: desc = 0.04
elif subtotal < 10000: desc = 0.07
else: desc = 0.11

total = subtotal * (1 - desc)
print(f"Valor sem desconto: R$ {subtotal:.2f}")
print(f"Valor com desconto ({desc*100}%): R$ {total:.2f}")