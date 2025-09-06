import types # Для проверки, что функция является генератором

def flat_generator(list_of_lists):
    # Перебираем каждый внутренний список
    for sublist in list_of_lists:
        # Перебираем каждый элемент внутри внутреннего списка
        for item in sublist:
            yield item # Возвращаем элемент

def test_2():
    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            flat_generator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):
        assert flat_iterator_item == check_item

    assert list(flat_generator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]

    assert isinstance(flat_generator(list_of_lists_1), types.GeneratorType)
    print("Test 2 passed!")

if __name__ == '__main__':
    test_2()