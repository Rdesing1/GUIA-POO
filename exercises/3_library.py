class Book:
    def __init__(self,id, title, author):
        self.id = id
        self.title = title 
        self.author = author
        self.stock = True


class Library:
    def __init__(self):
        self.books = []

    def add_book(self):
        id = input('id: ')
        title = input("title of book: ")
        author = input("author of book: ")

        new_book = Book(id,title, author)
        self.books.append(new_book)
        print('The book has been saved.')

    def select_books(self):
        print('                  ############# Aviable books ############')
        for i in self.books:
            book = vars(i)
            if(book['stock']):
                print(f'''
                ID: {book['id']} Title: {book['title']}, Author: {book['author']}, stock: {book['stock']}
                ''')

    def lend_book(self):
        self.select_books()
        id = input('What book do you want? ID: ')

book = Library()

while(True):
    options = int(input('''
    1) Add a book
    2) list books
    3) lend a book    
    4) Exit
    : '''))

    if(options < 1 or options > 4):
        print('Try again')
        print('option: ')

    if(options == 1):
        book.add_book()

    if(options == 2):
        book.select_books()

    if(options == 3):
       book.lend_book()

    if(options == 4):
        break
    