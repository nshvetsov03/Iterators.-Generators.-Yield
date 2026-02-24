import types

# Задание 1

class FlatIterator:

    def __init__(self, list_of_list):
        self.list_of_list = list_of_list
        self.outer_index = 0  # Индекс текущего подсписка
        self.inner_index = 0  # Индекс элемента внутри подсписка

    def __iter__(self):
        return self

    def __next__(self):
        # Проверяем, не кончились ли все подсписки
        if self.outer_index >= len(self.list_of_list):
            raise StopIteration

        # Получаем текущий подсписок
        current_list = self.list_of_list[self.outer_index]

        # Если элементы в текущем подсписке кончились → переходим к следующему
        if self.inner_index >= len(current_list):
            self.outer_index += 1
            self.inner_index = 0
            return self.__next__()  # Рекурсивно вызываем себя для следующего элемента

        # Получаем элемент и увеличиваем внутренний индекс
        item = current_list[self.inner_index]
        self.inner_index += 1

        return item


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


if __name__ == '__main__':
    test_1()


# Задание 2

import types

def flat_generator(list_of_lists):
    for digit in list_of_lists:
        for i in digit:
            yield i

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


if __name__ == '__main__':
    test_2()

# Задание 3

class FlatIterator:

    def __init__(self, list_of_list):
        self.list_of_list = list_of_list
        self.flat_list = []
        self.flatten(list_of_list)  # Рекурсивно распаковываем
        self.index = 0

    def flatten(self, nested_list):
        for item in nested_list:
            if isinstance(item, list):
                self.flatten(item)  # Рекурсивный вызов для вложенного списка
            else:
                self.flat_list.append(item)  # Добавляем элемент

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.flat_list):
            raise StopIteration

        item = self.flat_list[self.index]
        self.index += 1
        return item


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


if __name__ == '__main__':
    test_3()

# Задание 4

def flat_generator(list_of_list):
    for item in list_of_list:
        if isinstance(item, list):        # Если список
            yield from flat_generator(item)  # Вызываем себя(рекурсия)
        else:                             # Если значение
            yield item                    # Возвращаем элемент

def test_4():

    list_of_lists_2 = [
        [['a'], ['b', 'c']],
        ['d', 'e', [['f'], 'h'], False],
        [1, 2, None, [[[[['!']]]]], []]
    ]

    for flat_iterator_item, check_item in zip(
            flat_generator(list_of_lists_2),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    ):

        assert flat_iterator_item == check_item

    assert list(flat_generator(list_of_lists_2)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']

    assert isinstance(flat_generator(list_of_lists_2), types.GeneratorType)


if __name__ == '__main__':
    test_4()