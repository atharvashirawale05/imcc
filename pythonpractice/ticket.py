import random
from datetime import datetime
import threading


# Custom Exceptions
class DuplicateSeatException(Exception):
    pass


class InvalidCancellationException(Exception):
    pass


# Movie Class
class Movie:
    def __init__(self, movie_id, movie_name, ticket_price):
        self.movie_id = movie_id
        self.movie_name = movie_name
        self.ticket_price = ticket_price


# Booking Class
class Booking:
    def __init__(self, movie, seat_number):
        self.movie = movie
        self.seat_number = seat_number

        self.booking_number = random.randint(1000, 9999)
        self.booking_date = datetime.now()

        self.__seats_booked = 1

    # Getter
    def get_seats(self):
        return self.__seats_booked

    # Setter
    def set_seats(self, seats):
        if seats > 0:
            self.__seats_booked = seats
        else:
            print("Invalid number of seats")

    # Display Booking
    def display(self):
        print("\nBooking Details")
        print("Booking Number:", self.booking_number)
        print("Movie:", self.movie.movie_name)
        print("Seat:", self.seat_number)
        print("Seats Booked:", self.__seats_booked)
        print("Ticket Price:", self.movie.ticket_price)
        print("Booking Date:", self.booking_date)


# Booking Management
class BookingSystem:

    def __init__(self):
        self.booked_seats = []
        self.bookings = []
        self.lock = threading.Lock()

    # Seat Booking
    def book_seat(self, movie, seat_number):

        with self.lock:

            if seat_number in self.booked_seats:
                raise DuplicateSeatException("Seat already booked!")

            self.booked_seats.append(seat_number)

            booking = Booking(movie, seat_number)
            self.bookings.append(booking)

            print(threading.current_thread().name,
                  "successfully booked seat", seat_number)

            return booking

    # Ticket Cancellation
    def cancel_ticket(self, booking_number):

        with self.lock:

            for booking in self.bookings:

                if booking.booking_number == booking_number:

                    self.booked_seats.remove(booking.seat_number)
                    self.bookings.remove(booking)

                    print("Booking cancelled successfully!")
                    return

            raise InvalidCancellationException(
                "Invalid booking number. Cancellation failed!"
            )