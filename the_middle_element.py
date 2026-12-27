import sys


def main(numbers):
    """Сортирует номера и выводит 2 число из отсортированного списка."""
    sorted_numbers = sorted(numbers)
    return sorted_numbers[1]


if __name__ == '__main__':
    input_str = input()
    numbers = list(map(int, input_str.split()))
    output = main(numbers)
    print(output)
