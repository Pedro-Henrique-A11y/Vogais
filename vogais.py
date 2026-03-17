texto = "Pedro"
vogais = "aeiouAEIOU"
contagem = 0

for letra in texto:
    if letra in vogais:
        contagem += 1

print(f"Tem {contagem} vogais")