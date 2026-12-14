import json


def selection_sort(hooks):
    #Сортирует пары по координате выбором.
    for i in range(len(hooks) - 1):
        min_index = i
        for j in range(i + 1, len(hooks)):
            if hooks[j][1] < hooks[min_index][1]:
                min_index = j
        hooks[i], hooks[min_index] = hooks[min_index], hooks[i]


def place_pictures(hooks, k, d):
    #Жадно выбирает до k крючков с промежутками не меньше d.
    chosen = [hooks[0]]
    for hook in hooks[1:]:
        if len(chosen) == k:
            break
        if hook[1] - chosen[-1][1] >= d:
            chosen.append(hook)
    return chosen


def find_max_distance(hooks, k):
    #Бинарным поиском находит наибольший допустимый промежуток.
    left = 1
    right = (hooks[-1][1] - hooks[0][1]) // (k - 1)
    while left < right:
        middle = (left + right + 1) // 2
        if len(place_pictures(hooks, k, middle)) == k:
            left = middle
        else:
            right = middle - 1
    return left


def parse_sizes(line):
    #Разбирает и проверяет первую строку с n и k.
    parts = line.split()
    if len(parts) != 2:
        raise ValueError("В первой строке нужны два числа: n и k")
    n, k = int(parts[0]), int(parts[1])
    if not 2 <= k <= n <= 500:
        raise ValueError("Должно выполняться 2 <= k <= n <= 500")
    return n, k


def parse_hook(line):
    #Разбирает и проверяет строку с меткой и координатой.
    parts = line.split()
    if len(parts) != 2:
        raise ValueError("Нужны метка и координата")
    label, coordinate = parts[0], int(parts[1])
    if not (label.isascii() and label.isalpha()):
        raise ValueError("Метка должна состоять из латинских букв")
    if not 0 <= coordinate <= 1000000000:
        raise ValueError("Координата вне допустимого диапазона")
    return label, coordinate


def save_plan(path, distance, plan):
    #Записывает найденный план в файл JSON.
    data = {
        "distance": distance,
        "hooks": [
            {"label": label, "coordinate": coordinate}
            for label, coordinate in plan
        ],
    }
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)


def main():
    try:
        n, k = parse_sizes(input())
        hooks = []
        labels = set()
        coordinates = set()
        for _ in range(n):
            label, coordinate = parse_hook(input())
            if label in labels or coordinate in coordinates:
                raise ValueError("Метки и координаты не должны повторяться")
            labels.add(label)
            coordinates.add(coordinate)
            hooks.append((label, coordinate))
    except EOFError:
        print("Ошибка ввода: не хватает строк")
        return
    except ValueError as error:
        print("Ошибка ввода:", error)
        return

    selection_sort(hooks)
    distance = find_max_distance(hooks, k)
    plan = place_pictures(hooks, k, distance)

    print(f"Расстояние: {distance} см")
    for label, coordinate in plan:
        print(label, coordinate)

    try:
        save_plan("plan.json", distance, plan)
    except OSError as error:
        print("Ошибка сохранения:", error)


if __name__ == "__main__":
    main()