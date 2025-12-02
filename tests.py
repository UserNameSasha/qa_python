import pytest

from main import BooksCollector

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    #def test_add_new_book_add_two_books(self):
        # создаем экземпляр (объект) класса BooksCollector
        #collector = BooksCollector()

        # добавляем две книги
        #collector.add_new_book('Гордость и предубеждение и зомби')
        #collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        # проверяем, что добавилось именно две
        # словарь books_rating, который нам возвращает метод get_books_rating, имеет длину 2
        #assert len(collector.get_books_rating()) == 2

    # напиши свои тесты ниже
    # чтобы тесты были независимыми в каждом из них создавай отдельный экземпляр класса BooksCollector()

    def test_add_new_book(self):
        collector = BooksCollector()
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')
        assert collector.books_genre['Что делать, если ваш кот хочет вас убить'] == ''

    def test_add_new_book_duplicate(self):
        collector = BooksCollector()
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')  
        assert len(collector.books_genre) == 1    

    def test_add_new_book_long_name_more_40(self):
        collector = BooksCollector()
        long_name = "A" * 41
        collector.add_new_book(long_name)
        assert long_name not in collector.books_genre

    def test_add_new_book_length_is_0(self):
        collector = BooksCollector()
        collector.add_new_book("")
        assert "" not in collector.books_genre

    def test_set_book_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Кто сказал МЯУ')
        collector.set_book_genre('Кто сказал МЯУ', 'Ужасы')
        assert collector.get_book_genre('Кто сказал МЯУ') == 'Ужасы'        

    def test_get_book_genre(self):
        collector = BooksCollector()
        collector.add_new_book("Что делать, если ваш кот хочет вас убить")
        collector.set_book_genre("Что делать, если ваш кот хочет вас убить", "Комедии")
        assert collector.get_book_genre("Что делать, если ваш кот хочет вас убить") == "Комедии" 

    def test_get_books_with_specific_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')
        collector.set_book_genre('Что делать, если ваш кот хочет вас убить', 'Комедии')
        assert collector.get_books_with_specific_genre('Комедии') == ['Что делать, если ваш кот хочет вас убить']  

    def test_get_books_for_children(self):
        collector = BooksCollector()
        collector.add_new_book('Губка Боб')
        collector.set_book_genre('Губка Боб', 'Мультфильмы')
        assert 'Губка Боб' in collector.get_books_for_children() 

    def test_add_book_in_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('Хоббит')
        collector.add_book_in_favorites('Хоббит')
        assert 'Хоббит' in collector.get_list_of_favorites_books() 

    def test_delete_book_from_favorites(self):
        collector = BooksCollector()
        collector.delete_book_from_favorites('Хоббит')
        assert 'Хоббит'not in collector.get_list_of_favorites_books()

    def test_add_new_book_long_name_40(self):
        collector = BooksCollector()
        long_name = 'B' * 40
        collector.add_new_book(long_name)
        assert long_name in collector.books_genre

    def test_add_book_in_favorites_book_not_in_collection(self):
        collector = BooksCollector()    
        collector.add_book_in_favorites('Черная книга')
        assert 'Черная книга' not in collector.get_list_of_favorites_books()

    def test_get_books_not_for_children(self):
        collector = BooksCollector()
        collector.add_new_book('Некрономикон Книга Мертвых')
        collector.set_book_genre('Некрономикон Книга Мертвых', 'Ужасы')
        assert 'Некрономикон Книга Мертвых' not in collector.get_books_for_children()
        
                    


