nums = [1, 2, 3, 4, 5, 6]
soma_pares = 0
for n in nums:
    if n % 2 == 0:
        soma_pares += n
print(soma_pares)
