def max_subarray(a):
    """Алгоритм Кадане: один проход, O(n) по времени, O(1) по памяти.
    Возвращает (сумма, начало, конец) — индексы включительно."""
    if not a:
        raise ValueError("Массив не должен быть пустым")

    best_sum = cur_sum = a[0]
    best_start = best_end = cur_start = 0

    for i in range(1, len(a)):
        # Если текущая сумма отрицательна — выгоднее начать новый подмассив с a[i]
        if cur_sum < 0:
            cur_sum = a[i]
            cur_start = i
        else:
            cur_sum += a[i]

        if cur_sum > best_sum:
            best_sum = cur_sum
            best_start, best_end = cur_start, i

    return best_sum, best_start, best_end


if __name__ == "__main__":
    arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    s, l, r = max_subarray(arr)
    print(f"Сумма: {s}")
    print(f"Подмассив: {arr[l:r + 1]}")
    print(f"Индексы: с {l} по {r}")

    # Проверка на крайних случаях
    assert max_subarray(arr) == (6, 3, 6)
    assert max_subarray([-3, -1, -2]) == (-1, 1, 1)  # все отрицательные
    assert max_subarray([5]) == (5, 0, 0)            # один элемент
    assert max_subarray([1, 2, 3]) == (6, 0, 2)      # все положительные
