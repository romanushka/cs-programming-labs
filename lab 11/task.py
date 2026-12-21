def pick_symbol(votes):
    """Возвращает символ пикселя по множеству пар (станция, символ)."""
    counts = {}
    for _, symbol in votes:
        counts[symbol] = counts.get(symbol, 0) + 1

    if not counts:
        return "?"

    best = max(counts, key=counts.get)
    # Нужно строго больше половины проголосовавших станций
    if counts[best] * 2 > len(votes):
        return best
    return "?"


def main():
    height, width, count = map(int, input().split())

    # (строка, столбец) -> множество пар (станция, символ);
    # повторные сообщения в множестве не дублируются
    messages = {}
    for _ in range(count):
        row, col, station, symbol = input().split()
        cell = (int(row), int(col))
        messages.setdefault(cell, set()).add((station, symbol))

    picture = {}
    for row in range(height):
        for col in range(width):
            picture[row, col] = pick_symbol(messages.get((row, col), set()))

    for row in range(height):
        print("".join(picture[row, col] for col in range(width)))

    unknown = filter(lambda cell: picture[cell] == "?", picture)
    requests = map(
        lambda cell: (cell[0], cell[1], len(messages.get(cell, set()))),
        unknown,
    )
    # Сначала по числу голосов, затем по строке и столбцу
    queue = sorted(requests, key=lambda item: (item[2], item[0], item[1]))

    if not queue:
        print("Повторить: нет")
        return

    print("Повторить:")
    for row, col, votes in queue:
        print(row, col, votes)


if __name__ == "__main__":
    main()
