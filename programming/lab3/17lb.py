def raschet(v=None, t=None, s=None, ed="m"):
    """Находит скорость, время или расстояние."""
    if s is None:
        otvet = v * t
        return f"Расстояние: {otvet} {ed}"
    elif v is None:
        otvet = s / t
        return f"Скорость: {otvet} {ed}/s"
    elif t is None:
        otvet = s / v
        return f"Время: {otvet} s"


def redaktor(spisok, **kwargs):
    """Меняет или удаляет оценки по предметам."""
    result = spisok.copy()
    for key, znach in kwargs.items():
        if znach is None:
            if key in result:
                del result[key]
        else:
            result[key] = znach
    return result


def sum_m(m1, m2):
    """Складывает две матрицы."""
    return [[m1[i][j] + m2[i][j] for j in range(len(m1[0]))] for i in range(len(m1))]


print(raschet(v=10, t=5))
print(redaktor({"математика": 4, "информатика": 5}, математика=5))
print(sum_m([[1, 2], [3, 4]], [[5, 6], [7, 8]]))
