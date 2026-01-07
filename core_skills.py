import random
# rand_list =

# list_comprehension_below_10 =

# list_comprehension_below_10 =

def filter_by_list_comprehension(number_list: list[int]) -> list[int]:
    return [num for num in number_list if num < 10]


def filter_number_list(number_list: list[int]) -> list[int]:
    return list(filter(lambda x: x < 10, number_list))


if __name__ == '__main__':
    numbers_list: list[int] = [1, 2, 4, 10, 20, 19, 12, 13, 11, 5, 2, 3]
    print(filter_by_list_comprehension(number_list=numbers_list))
    print(filter_number_list(number_list=numbers_list))
