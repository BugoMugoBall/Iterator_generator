# class FlatIterator:
#
#     def __init__(self, list_of_list):
#         ...
#
#     def __iter__(self):
#         ...
#         return self
#
#     def __next__(self):
#         ...
#         return item
#
#
# def test_1():
#
#     list_of_lists_1 = [
#         ['a', 'b', 'c'],
#         ['d', 'e', 'f', 'h', False],
#         [1, 2, None]
#     ]
#
#     for flat_iterator_item, check_item in zip(
#             FlatIterator(list_of_lists_1),
#             ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
#     ):
#
#         assert flat_iterator_item == check_item
#
#     assert list(FlatIterator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
#
#
# if __name__ == '__main__':
#     test_1()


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

        # Получаем текущий вложенный список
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
            # Это гарантирует, что мы найдем первый элемент следующего списка
            # или выбросим StopIteration, если больше списков нет.
            return self.__next__()

def test_1():
    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):
        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    print("Test 1 passed!")

if __name__ == '__main__':
    test_1()