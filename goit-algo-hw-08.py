from __future__ import annotations

from dataclasses import dataclass
import heapq
from typing import Iterable, List, Sequence, Tuple, Union

Number = Union[int, float]

@dataclass(frozen=True)
class MergeStep:
    """Один крок з'єднання кабелів."""

    a: Number
    b: Number
    cost: Number  # a + b


def min_cost_to_connect_cables(
    lengths: Sequence[Number] | Iterable[Number],
    *,
    return_steps: bool = False,
) -> Number | Tuple[Number, List[MergeStep]]:
    """
    Обчислює мінімальні загальні витрати на з'єднання кабелів.

    Алгоритм:
    - покласти всі довжини в мін-купу
    - поки у купі більше 1 елемента:
        - дістати два мінімальні
        - об'єднати їх (вартість = сума)
        - додати суму назад у купу
        - накопичувати витрати

    Час: O(n log n), пам'ять: O(n)

    Args:
        lengths: довжини кабелів (невід'ємні числа).
        return_steps: якщо True — повертає також список кроків з'єднань.

    Returns:
        Мінімальна сумарна вартість або (вартість, кроки) якщо return_steps=True.
    """

    heap: List[Number] = list(lengths)
    if not heap:
        return (0, []) if return_steps else 0

    for x in heap:
        if x < 0:
            raise ValueError("Довжини кабелів мають бути невід'ємними.")

    if len(heap) == 1:
        return (0, []) if return_steps else 0

    heapq.heapify(heap)

    total_cost: Number = 0
    steps: List[MergeStep] = []

    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        cost = a + b
        total_cost += cost
        heapq.heappush(heap, cost)
        if return_steps:
            steps.append(MergeStep(a=a, b=b, cost=cost))

    return (total_cost, steps) if return_steps else total_cost


def _demo() -> None:
    cables = [4, 3, 2, 6]
    total, steps = min_cost_to_connect_cables(cables, return_steps=True)
    print("Кабелі:", cables)
    print("Мінімальні витрати:", total)
    print("Кроки з'єднання:")
    for i, s in enumerate(steps, start=1):
        print(f"  {i}. {s.a} + {s.b} = {s.cost}")


if __name__ == "__main__":
    _demo()


