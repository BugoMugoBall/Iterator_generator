class FlatIterator:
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
    list_of_lists_2 = [
        [['a'], ['b', 'c']],
        ['d', 'e', [['f'], 'h'], False],
        [1, 2, None, [[[[['!']]]]], []]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_2),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    ):
        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_2)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    print("Test 3 passed!")


if __name__ == '__main__':
    test_3()