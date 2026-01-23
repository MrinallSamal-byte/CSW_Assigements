"""
Assignment 6 - Question 10
Design a Python class to represent a book in a library system, storing details such as L3, L4 title, author, ISBN number, availability status, and the number of copies. Include methods to issue a book (decrease copies), return a book (increase copies), and check if a book is available. Finally, create multiple book objects and simulate issuing and returning books to demonstrate how the system works. -END-
"""

# Solution for Question 10

class Book:
    """Class to represent a book in a library system"""
    
    def __init__(self, title, author, isbn, copies):
        """Initialize book with title, author, ISBN, and number of copies"""
        self.title = title
        self.author = author
        self.isbn = isbn
        self.copies = copies
    
    def is_available(self):
        """Check if book is available"""
        return self.copies > 0
    
    def issue_book(self):
        """Issue a book (decrease copies)"""
        if self.is_available():
            self.copies -= 1
            print(f"Book '{self.title}' issued successfully.")
            print(f"Remaining copies: {self.copies}")
            return True
        else:
            print(f"Sorry! Book '{self.title}' is not available.")
            return False
    
    def return_book(self):
        """Return a book (increase copies)"""
        self.copies += 1
        print(f"Book '{self.title}' returned successfully.")
        print(f"Available copies: {self.copies}")
    
    def display_details(self):
        """Display book details"""
        availability = "Available" if self.is_available() else "Not Available"
        print(f"\nTitle: {self.title}")
        print(f"Author: {self.author}")
        print(f"ISBN: {self.isbn}")
        print(f"Copies: {self.copies}")
        print(f"Status: {availability}")
        print("-" * 60)


def main():
    """Main function for Question 10"""
    print("Library Management System")
    print("=" * 60)
    
    # Create multiple book objects
    book1 = Book("Python Programming", "John Smith", "978-1234567890", 5)
    book2 = Book("Data Structures", "Jane Doe", "978-0987654321", 3)
    book3 = Book("Machine Learning", "Alice Johnson", "978-1122334455", 2)
    
    # Display initial book details
    print("\nInitial Library Inventory:")
    print("=" * 60)
    book1.display_details()
    book2.display_details()
    book3.display_details()
    
    # Simulate issuing books
    print("\n" + "=" * 60)
    print("Issuing Books:")
    print("=" * 60)
    book1.issue_book()
    print()
    book1.issue_book()
    print()
    book2.issue_book()
    print()
    
    # Simulate returning books
    print("\n" + "=" * 60)
    print("Returning Books:")
    print("=" * 60)
    book1.return_book()
    print()
    book2.return_book()
    print()
    
    # Issue all copies of a book
    print("\n" + "=" * 60)
    print("Issuing all copies of 'Machine Learning':")
    print("=" * 60)
    book3.issue_book()
    print()
    book3.issue_book()
    print()
    # Try to issue when no copies available
    book3.issue_book()
    
    # Display final book details
    print("\n" + "=" * 60)
    print("Final Library Inventory:")
    print("=" * 60)
    book1.display_details()
    book2.display_details()
    book3.display_details()

if __name__ == "__main__":
    main()
