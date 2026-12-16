def invert_dict(d: dict) -> dict:
    # Проходим по уникальным значениям исходного словаря,
    # для каждого собираем список подходящих ключей.
    return {v: [k for k, val in d.items() if val == v] for v in set(d.values())}


# Пример использования
original = {"a": 1, "b": 2, "c": 1, "d": 3}
inverted = invert_dict(original)

print("Исходный словарь:", original)
print("Инвертированный: ", inverted)