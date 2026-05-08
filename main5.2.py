r = ""
while True:
    word = input("Введите слово (или 'stop' для завершения): ")
    if word == "stop":
        break
    r += word + " "

print(r)