from typing import Callable, Generator
import re

def generator_numbers(text: str) -> Generator[float, None, None]:
    number_pattern = r'\b\d+(?:\.\d+)?\b'
    for match in re.finditer(number_pattern, text):
        number_str = match.group(0)
        try:
            yield float(number_str)
        except ValueError:
            pass


def sum_profit(text: str, func: Callable[[str], Generator[float, None, None]]) -> float:
    numbers_generator = func(text)
    total_sum = sum(numbers_generator)
    return total_sum