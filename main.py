unique_ips = set()      # множество для уникальных IP
count_200 = {}          # словарь для подсчёта статусов 200

with open("logs.txt", "r", encoding="utf-8") as file:
    for line in file:
        ip, status = line.split()   # делим строку на две части по пробелу
        ip = ip[1:-1]               # убираем скобки [ ] у IP
        status = status[1:-1]       # убираем скобки [ ] у статуса

        unique_ips.add(ip)          # добавляем IP в множество (дубликаты сами отсеются)

        if status == "200":
            count_200[ip] = count_200.get(ip, 0) + 1  # увеличиваем счётчик для этого IP

print("Уникальные IP:", unique_ips)
print("Количество запросов 200:", count_200)