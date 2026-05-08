n = int(input("Введите количество слов: "))
r = ""
for i in range(n):
    word = input("Введите слово " + str(i+1) + ": ")
    r += word + " "

print(r)

