def prime_generator():
    """Бесконечный генератор простых чисел."""
    num = 2
    while True:
        is_prime = True
        # Проверяем делители до корня из числа
        for divisor in range(2, int(num**0.5) + 1):
            if num % divisor == 0:
                is_prime = False
                break
        if is_prime:
            yield num
        num += 1


# Получаем первые 20 простых чисел
gen = prime_generator()
first_20_primes = [next(gen) for _ in range(20)]

print("Первые 20 простых чисел:")
print(first_20_primes)