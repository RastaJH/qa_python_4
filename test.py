import pytest

class TestBooksCollector:

        @pytest.fixture
        def collector(self):
            return BooksCollector()

        @pytest.mark.parametrize('name, expected', [
            ('Гарри Поттер', True),
         ('Очень длинное название книги которое превышает 40 символов', False),
         ('', False),
          (None, False)
         ], 
         ids=['valid', 'too_long', 'empty', 'none']
        )
    
        def test_add_new_book(self, collector, name, expected):
            collector.add_new_book(name)
            assert (name in collector.books_genre) == expected

        def test_set_book_genre_valid(self, collector):
            collector.add_new_book('Книга')
            collector.set_book_genre('Книга', 'Фантастика')
            assert collector.get_book_genre('Книга') == 'Фантастика'

        def test_set_book_genre_invalid(self, collector):
            collector.add_new_book('Книга')
            collector.set_book_genre('Книга', 'Несуществующий жанр')
            assert collector.get_book_genre('Книга') == ''

        def test_get_book_genre(self, collector):
            collector.add_new_book('Книга')
            assert collector.get_book_genre('Книга') == ''

        @pytest.mark.parametrize('genre, expected_count', [
            ('Фантастика', 1),
            ('Ужасы', 0),
            ('Несуществующий жанр', 0)
        ])

        def test_get_books_with_specific_genre(self, collector, genre, expected_count):
            """Тест получения книг по жанру"""
            collector.add_new_book('Книга')
            collector.set_book_genre('Книга', 'Фантастика')
            assert len(collector.get_books_with_specific_genre(genre)) == expected_count

        def test_get_books_genre(self, collector):
            collector.add_new_book('Книга1')
            collector.add_new_book('Книга2')
            assert len(collector.get_books_genre()) == 2

        @pytest.mark.parametrize('genre, expected', [
            ('Фантастика', True),
            ('Ужасы', False),
            ('Мультфильмы', True),
            ('', False)
        ])

        def test_get_books_for_children(self, collector, genre, expected):
            collector.add_new_book('Книга')
            if genre:
                collector.set_book_genre('Книга', genre)
            result = 'Книга' in collector.get_books_for_children()
            assert result == expected

        def test_add_book_in_favorites(self, collector):
            collector.add_new_book('Книга')
            collector.add_book_in_favorites('Книга')
            assert 'Книга' in collector.get_list_of_favorites_books()

        def test_add_book_in_favorites_twice(self, collector):
            collector.add_new_book('Книга')
            collector.add_book_in_favorites('Книга')
            collector.add_book_in_favorites('Книга')
            assert len(collector.get_list_of_favorites_books()) == 1

        def test_delete_book_from_favorites(self, collector):
            collector.add_new_book('Книга')
            collector.add_book_in_favorites('Книга')
            collector.delete_book_from_favorites('Книга')
            assert 'Книга' not in collector.get_list_of_favorites_books()

        def test_get_list_of_favorites_books(self, collector):
            collector.add_new_book('Книга1')
            collector.add_new_book('Книга2')
            collector.add_book_in_favorites('Книга1')
            assert collector.get_list_of_favorites_books() == ['Книга1']
 
        def test_get_book_genre_positive(self, book_with_genre):
        assert book_with_genre.get_book_genre('Книга с жанром') == 'Фантастика'