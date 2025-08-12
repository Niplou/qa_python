import pytest
from main import BooksCollector

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    def test_add_new_book_add_two_books(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем две книги
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        # проверяем, что добавилось именно две
        # словарь books_rating, который нам возвращает метод get_books_rating, имеет длину 2
        assert len(collector.get_books_genre()) == 2

    # напиши свои тесты ниже
    # чтобы тесты были независимыми в каждом из них создавай отдельный экземпляр класса BooksCollector()

    def test_add_new_book_no_genre(self, collector):
        collector.add_new_book('Властелин колец')
        assert collector.books_genre['Властелин колец'] == ''

    def test_set_book_genre_book_genre_added(self, collector):
        collector.add_new_book('Гарри Поттер')
        collector.set_book_genre('Гарри Поттер', 'Фантастика')
        assert collector.books_genre['Гарри Поттер'] == 'Фантастика'

    def test_get_book_genre_correct_genre_returned(self, collector):
        collector.add_new_book('Гарри Поттер')
        collector.set_book_genre('Гарри Поттер', 'Фантастика')
        assert collector.get_book_genre('Гарри Поттер') == 'Фантастика'

    def test_get_books_with_specific_genre_returns_correct_books(self, collector):
        collector.add_new_book('Гарри Поттер')
        collector.set_book_genre('Гарри Поттер', 'Фантастика')
        collector.add_new_book('Оно')
        collector.set_book_genre('Оно', 'Ужасы')
        collector.add_new_book('Доктор Кто')
        collector.set_book_genre('Доктор Кто', 'Фантастика')
        result = collector.get_books_with_specific_genre('Фантастика')
        assert sorted(result) == sorted(['Гарри Поттер', 'Доктор Кто'])

    def test_get_books_genre_returns_all_books(self, collector):
        collector.add_new_book('Гарри Поттер')
        collector.set_book_genre('Гарри Поттер', 'Фантастика')
        collector.add_new_book('Оно')
        collector.set_book_genre('Оно', 'Ужасы')
        collector.add_new_book('Кот в сапогах')
        collector.set_book_genre('Кот в сапогах', 'Комедии')
        expected = {
            'Гарри Поттер': 'Фантастика',
            'Оно': 'Ужасы',
            'Кот в сапогах': 'Комедии'
        }
        assert collector.get_books_genre() == expected

    def test_get_books_for_children_filters_appropriate_books(self, collector):
        collector.add_new_book('Кот в сапогах')
        collector.set_book_genre('Кот в сапогах', 'Комедии')
        collector.add_new_book('Оно')
        collector.set_book_genre('Оно', 'Ужасы')
        collector.add_new_book('Маша и Медведь')
        collector.set_book_genre('Маша и Медведь', 'Мультфильмы')
        result = collector.get_books_for_children()
        assert sorted(result) == sorted(['Кот в сапогах', 'Маша и Медведь'])

    def test_add_book_in_favorites_adds_book(self, collector):
        collector.add_new_book('Гарри Поттер')
        collector.add_book_in_favorites('Гарри Поттер')
        assert 'Гарри Поттер' in collector.favorites

    def test_delete_book_from_favorites_removes_book(self, collector):
        collector.add_new_book('Гарри Поттер')
        collector.add_book_in_favorites('Гарри Поттер')
        collector.delete_book_from_favorites('Гарри Поттер')
        assert 'Гарри Поттер' not in collector.favorites

    def test_get_list_of_favorites_books_returns_all(self, collector):
        collector.add_new_book('Гарри Поттер')
        collector.add_new_book('Кот в сапогах')
        collector.add_book_in_favorites('Гарри Поттер')
        collector.add_book_in_favorites('Кот в сапогах')
        result = collector.get_list_of_favorites_books()
        assert sorted(result) == sorted(['Гарри Поттер', 'Кот в сапогах'])
        