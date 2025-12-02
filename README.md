# qa_python


def test_add_new_book(self): добавляет новую книгу в словарь без указания жанра
    

def test_add_new_book_duplicate(self): проверка что дубликат книги не добавляется
        

def test_add_new_book_long_name_more_40(self): проверка что книга с именем длиннее 40 символов не добавляется
    

def test_add_new_book_length_is_0(self): проверка что книга без имени не добавляется
   

def test_set_book_genre(self): тест на установку жанра
           

def test_get_book_genre(self): тест на получение жанра книги по имени
   

def test_get_books_with_specific_genre(self):тест на получение список книг с определённым жанром
     

def test_get_books_for_children(self): возвращает книги, которые подходят детям
     

def test_add_book_in_favorites(self): проветра добавления книги в Избранное
     

def test_delete_book_from_favorites(self): проверка на удаление книги из Избранного
    
def test_add_new_book_long_name_40(self): теста на проверку границы в 40 символов
    
def test_add_book_in_favorites_book_not_in_collection(self): тест на добавление в избранное книги, которая не была добавлена в коллекцию книг
        
def test_get_books_not_for_children(self): теста с добавлением книг, которые попадают под ограничение
               
                      