class Book:
    def __init__(self, title, author, isbn, copies):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.copies = copies
    
    def issue_book(self):
        if self.copies > 0:
            self.copies -= 1
            print(f"Book '{self.title}' issued. Remaining copies: {self.copies}")
        else:
            print(f"Book '{self.title}' not available")
    
    def return_book(self):
        self.copies += 1
        print(f"Book '{self.title}' returned. Total copies: {self.copies}")
    
    def is_available(self):
        return self.copies > 0

book1 = Book("Python Programming", "John Doe", "123456", 5)
book1.issue_book()
book1.issue_book()
book1.return_book()
print(f"Available: {book1.is_available()}")
