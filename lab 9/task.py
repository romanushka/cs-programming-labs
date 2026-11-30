import math


def analyze(levels, threshold):
    min_level = levels[0]
    max_level = levels[0]
    total_q = 0.0
    total_count = 0

    loud_count = 0
    first_loud = None   #счет громк сек
    last_loud = None

    cur_start = None
    cur_q = 0.0

    best_start = None
    best_end = None
    best_len = 0
    best_q = 0.0

    for i, lvl in enumerate(levels):
        if lvl < min_level:
            min_level = lvl
        if lvl > max_level:
            max_level = lvl

        q = 10.0 ** (lvl / 10.0)
        total_q += q
        total_count += 1

        if lvl >= threshold:
            loud_count += 1
            if first_loud is None:
                first_loud = i
            last_loud = i

            if cur_start is None:
                cur_start = i
                cur_q = q
            else:
                cur_q += q

            cur_len = i - cur_start + 1
            if cur_len > best_len:
                best_len = cur_len
                best_start = cur_start
                best_end = i
                best_q = cur_q
        else:
            cur_start = None
            cur_q = 0.0

    total_leq = 10.0 * math.log10(total_q / total_count)
    best_leq = 10.0 * math.log10(best_q / best_len) if best_len > 0 else None

    return {
        "min_level": min_level,
        "max_level": max_level,
        "total_leq": total_leq,
        "loud_count": loud_count,
        "first_loud": first_loud,
        "last_loud": last_loud,
        "best_start": best_start,
        "best_end": best_end,
        "best_leq": best_leq,
    }


def main():
    threshold_line = input().strip()
    levels_line = input().strip()

    if not levels_line:
        print("Нет записи")
        return

    threshold = float(threshold_line)
    levels = [float(x) for x in levels_line.split()]

    res = analyze(levels, threshold)

    print(f"Уровень: от {res['min_level']:.1f} до {res['max_level']:.1f} дБ")
    print(f"Эквивалентный уровень записи: {res['total_leq']:.1f} дБ")
    print(f"Громких секунд: {res['loud_count']}")

    if res["loud_count"] == 0:
        print("Первая громкая секунда: нет")
        print("Последняя громкая секунда: нет")
        print("Самый длинный фрагмент: нет")
        print("Эквивалентный уровень фрагмента: нет")
    else:
        print(f"Первая громкая секунда: {res['first_loud']}")
        print(f"Последняя громкая секунда: {res['last_loud']}")
        print(f"Самый длинный фрагмент: {res['best_start']}-{res['best_end']}")
        print(f"Эквивалентный уровень фрагмента: {res['best_leq']:.1f} дБ")


if __name__ == "__main__":
    main()