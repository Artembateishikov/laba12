# name = input("Введите свою фамилию: ")
#
# vowels = "аеёиоыэюя"
# count = 0
#
# for letter in name.lower():
#     if letter in vowels:
#         count += 1
#
# result = (count % 15) % 17
#
# print("Количество гласных", count)
# print("Номер вашего варианта:", result)

d = {'x': [1, 2, 3], 'y': [4, 5], 'z': []}

for key in d:
    d[key] = sum(d[key])

print(d)
