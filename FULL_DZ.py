import types


# --- Задание 1: FlatIterator (плоский итератор для списка списков) ---
class FlatIterator:
    def __init__(self, list_of_list):
        self.list_of_list = list_of_list
        self.current_list_index = 0  # Индекс текущего вложенного списка
        self.current_item_index = 0  # Индекс текущего элемента внутри вложенного списка

    def __iter__(self):
        return self

    def __next__(self):
        # Проверяем, не закончились ли все списки
        if self.current_list_index >= len(self.list_of_list):
            raise StopIteration

        current_list = self.list_of_list[self.current_list_index]

        # Проверяем, есть ли еще элементы в текущем списке
        if self.current_item_index < len(current_list):
            item = current_list[self.current_item_index]
            self.current_item_index += 1
            return item
        else:
            # Переходим к следующему списку
            self.current_list_index += 1
            self.current_item_index = 0
            # Рекурсивно вызываем __next__ для обработки следующего списка
            return self.__next__()


def test_1():
    print("--- Running Test 1 (FlatIterator) ---")
    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    # Проверка итерации по элементам
    expected_list_1 = ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    actual_list_1 = []
    for flat_iterator_item in FlatIterator(list_of_lists_1):
        actual_list_1.append(flat_iterator_item)

    assert actual_list_1 == expected_list_1, f"Test 1 failed: Iteration mismatch. Expected {expected_list_1}, got {actual_list_1}"

    # Проверка преобразования в список
    assert list(FlatIterator(
        list_of_lists_1)) == expected_list_1, f"Test 1 failed: List conversion mismatch. Expected {expected_list_1}, got {list(FlatIterator(list_of_lists_1))}"

    print("Test 1 passed!")


# --- Задание 2: flat_generator (генератор для списка списков) ---
def flat_generator(list_of_lists):
    for sublist in list_of_lists:
        for item in sublist:
            yield item


def test_2():
    print("\n--- Running Test 2 (flat_generator) ---")
    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    # Проверка итерации по элементам
    expected_list_2 = ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    actual_list_2 = []
    for flat_iterator_item in flat_generator(list_of_lists_1):
        actual_list_2.append(flat_iterator_item)

    assert actual_list_2 == expected_list_2, f"Test 2 failed: Iteration mismatch. Expected {expected_list_2}, got {actual_list_2}"

    # Проверка преобразования в список
    assert list(flat_generator(
        list_of_lists_1)) == expected_list_2, f"Test 2 failed: List conversion mismatch. Expected {expected_list_2}, got {list(flat_generator(list_of_lists_1))}"

    # Проверка, что это генератор
    assert isinstance(flat_generator(list_of_lists_1), types.GeneratorType)
    print("Test 2 passed!")


# --- Задание 3: FlatIterator с любой глубиной вложенности ---
class FlatIteratorDeep:  # Переименовал, чтобы избежать конфликта с FlatIterator из задания 1
    def __init__(self, list_of_list):
        # Инициализируем стек, в который будем помещать элементы (или списки)
        # В стек будем помещать элементы в обратном порядке, чтобы при pop()
        # мы получали их в нужном порядке (сначала самые "левые" элементы).
        self.stack = list(reversed(list_of_list))

    def __iter__(self):
        return self

    def __next__(self):
        while self.stack:
            current = self.stack.pop()  # Берем последний элемент (или список) из стека

            if isinstance(current, list):
                # Если это список, добавляем его элементы в стек в обратном порядке
                # чтобы они обрабатывались в правильной последовательности
                self.stack.extend(list(reversed(current)))
            else:
                # Если это не список (т.е. обычный элемент), возвращаем его
                return current

        # Если стек пуст, значит, все элементы были обработаны
        raise StopIteration


def test_3():
    print("\n--- Running Test 3 (FlatIteratorDeep) ---")
    list_of_lists_2 = [
        [['a'], ['b', 'c']],
        ['d', 'e', [['f'], 'h'], False],
        [1, 2, None, [[[[['!']]]]], []]
    ]

    # Проверка итерации по элементам
    expected_list_3 = ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    actual_list_3 = []
    for flat_iterator_item in FlatIteratorDeep(list_of_lists_2):
        actual_list_3.append(flat_iterator_item)

    assert actual_list_3 == expected_list_3, f"Test 3 failed: Iteration mismatch. Expected {expected_list_3}, got {actual_list_3}"

    # Проверка преобразования в список
    assert list(FlatIteratorDeep(
        list_of_lists_2)) == expected_list_3, f"Test 3 failed: List conversion mismatch. Expected {expected_list_3}, got {list(FlatIteratorDeep(list_of_lists_2))}"
    print("Test 3 passed!")


if __name__ == '__main__':
    test_1()
    test_2()
    test_3()