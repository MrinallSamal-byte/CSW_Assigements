"""
Assignment 6 - Question 7
Design a Python program to simulate a ticket booking system for a cinema hall. Each L2, L3 ticket should have attributes such as movie name, show time, seat number, and ticket price. Use a constructor to initialize these attributes when creating a ticket. Implement methods to display ticket details and calculate the total price for multiple tickets. Simulate booking multiple tickets, display each ticket’s details, and show the total amount to be paid.
"""

# Solution for Question 7

class Ticket:
    """Class to represent a cinema ticket"""
    
    def __init__(self, movie_name, show_time, seat_number, ticket_price):
        """Initialize ticket with movie name, show time, seat number, and price"""
        self.movie_name = movie_name
        self.show_time = show_time
        self.seat_number = seat_number
        self.ticket_price = ticket_price
    
    def display_details(self):
        """Display ticket details"""
        print("-" * 50)
        print(f"Movie: {self.movie_name}")
        print(f"Show Time: {self.show_time}")
        print(f"Seat Number: {self.seat_number}")
        print(f"Ticket Price: ${self.ticket_price:.2f}")
        print("-" * 50)
    
    @staticmethod
    def calculate_total_price(tickets):
        """Calculate total price for multiple tickets"""
        total = sum(ticket.ticket_price for ticket in tickets)
        return total


def main():
    """Main function for Question 7"""
    # Create list to store tickets
    tickets = []
    
    # Book multiple tickets
    print("Cinema Hall Ticket Booking System")
    print("=" * 50)
    
    # Ticket 1
    ticket1 = Ticket("Avengers: Endgame", "7:00 PM", "A12", 15.50)
    tickets.append(ticket1)
    
    # Ticket 2
    ticket2 = Ticket("Avengers: Endgame", "7:00 PM", "A13", 15.50)
    tickets.append(ticket2)
    
    # Ticket 3
    ticket3 = Ticket("Spider-Man", "9:30 PM", "B5", 12.00)
    tickets.append(ticket3)
    
    # Display details of all tickets
    print("\nBooked Tickets:")
    for i, ticket in enumerate(tickets, 1):
        print(f"\nTicket {i}:")
        ticket.display_details()
    
    # Calculate and display total price
    total_price = Ticket.calculate_total_price(tickets)
    print("\n" + "=" * 50)
    print(f"Total Amount to be Paid: ${total_price:.2f}")
    print("=" * 50)

if __name__ == "__main__":
    main()
