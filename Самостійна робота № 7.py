n = 30

primes = []
for candidate in range(2, n + 1):
    is_prime = True
    for divisor in range(2, candidate):
        if candidate % divisor == 0:
            is_prime = False
            break
    if is_prime:
        primes.append(candidate)

expression = "+".join(str(prime) for prime in primes)

print(f"Сума простих чисел від 2 до {n} ({expression}): {sum(primes)}")

