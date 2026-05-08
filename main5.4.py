import random

correct_answers = 0
errors = 0

while errors < 3:
    a = random.randint(1, 10)
    b = random.randint(1, 10)

    answer = int(input(str(a) + " + " + str(b) + " = "))

    if answer == a + b:
        print("Правильно")
        correct_answers += 1
    else:
        print("Неправильно")
        errors += 1

print("Игра окончена. Правильных ответов: " + str(correct_answers))