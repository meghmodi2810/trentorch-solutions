def countdown_with_skip(start: int) -> list:
    """
    Using a while loop, count down from `start` to 1 (inclusive),
    appending each number to a list, but skip appending any
    number that is exactly 3 (use continue for this).
    Do not use break here.
    Return the resulting list.
    """
    list_of_numbers = []
    while start > 0:
        if start == 3:
            start -= 1
            continue

        list_of_numbers.append(start)
        start -= 1

    return list_of_numbers


def find_first_negative(numbers: list) -> int | None:
    i = 0

    while i < len(numbers):
        if numbers[i] < 0:
            result = numbers[i]
            break

        i += 1
    else:
        return None

    return result


def sum_with_index(numbers: list) -> dict:
    """
    Using a for loop with enumerate(), build and return a
    dictionary mapping each index to the running sum of all
    numbers up to and including that index.

    Example: sum_with_index([10, 20, 30])
    -> {0: 10, 1: 30, 2: 60}
    """
    result = {}
    total = 0

    for index, value in enumerate(numbers):
        total += value
        result[index] = total

    return result

def manual_iteration_trace(items: list) -> list:
    iterator = iter(items)
    result = []

    while True:
        try:
            value = next(iterator)
            result.append(value)
        except StopIteration:
            break

    return result
