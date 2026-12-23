"""Замер производительности двух реализаций пайплайна (Этап 2)."""
import platform
import timeit
from review_queue import load_data, pipeline_1_comprehension, pipeline_2_functional

REPEATS = 1000


def main():
    rows = load_data('data/final/enrollments_raw.csv')

    # Берем лучший из пяти замеров, чтобы уменьшить влияние фоновой нагрузки
    time_1 = min(timeit.repeat(lambda: pipeline_1_comprehension(rows), number=REPEATS, repeat=5))
    time_2 = min(timeit.repeat(lambda: pipeline_2_functional(rows), number=REPEATS, repeat=5))

    if time_1 < time_2:
        conclusion = "быстрее pipeline_1_comprehension"
    else:
        conclusion = "быстрее pipeline_2_functional"

    report = (
        "Замер производительности двух реализаций пайплайна (Этап 2).\n\n"
        "Сравнивались функции pipeline_1_comprehension и pipeline_2_functional.\n"
        f"Модуль timeit, {REPEATS} повторений, лучший из 5 замеров.\n"
        f"Строк в данных: {len(rows)}. "
        f"Среда: Python {platform.python_version()}, {platform.system()}.\n\n"
        "Результаты:\n"
        f"- pipeline_1_comprehension: {time_1:.4f} сек.\n"
        f"- pipeline_2_functional: {time_2:.4f} сек.\n\n"
        "Вывод: обе реализации эквивалентны по результату, "
        f"на этих данных {conclusion}.\n"
    )
    with open('performance.txt', 'w', encoding='utf-8') as f:
        f.write(report)
    print(report)


if __name__ == '__main__':
    main()
