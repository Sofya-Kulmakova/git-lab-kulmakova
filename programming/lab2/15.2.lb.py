try:
    with open("matrix.txt", "r", encoding="utf-8") as file:
        m = [[int(z) for z in stroka.split()] for stroka in file]

    polozh = []
    summa = 0

    for stroka in m:
        for z in stroka:
            if z > 0:
                polozh.append(z)
                summa += z

    with open("result.txt", "w", encoding="utf-8") as file:
        file.write("положительные: " + " ".join(map(str, polozh)) + "\n")
        file.write("сумма: " + str(summa) + "\n")

    print("результат в result.txt")

except FileNotFoundError:
    print("не удается найти файл")
except PermissionError:
    print("еет разрешения доступа")
except:
    print("произошла какая-то ошибка")
