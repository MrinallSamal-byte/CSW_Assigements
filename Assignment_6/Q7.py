class Ticket:
    def __init__(self, movie, show_time, seat, price):
        self.movie = movie
        self.show_time = show_time
        self.seat = seat
        self.price = price
    
    def display(self):
        print(f"Movie: {self.movie}, Show: {self.show_time}, Seat: {self.seat}, Price: ${self.price}")
    
    @staticmethod
    def calculate_total(tickets):
        return sum(ticket.price for ticket in tickets)

tickets = [
    Ticket("Avatar", "7:00 PM", "A1", 15),
    Ticket("Avatar", "7:00 PM", "A2", 15),
    Ticket("Avatar", "7:00 PM", "A3", 15)
]

for ticket in tickets:
    ticket.display()

print(f"Total amount: ${Ticket.calculate_total(tickets)}")
