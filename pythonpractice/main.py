from ticket import *
import threading


# Create Movie Object
movie = Movie(101, "Avengers", 200)

# Create Booking System
system = BookingSystem()


# Function for Multithreading
def process_booking(seat):

    try:
        booking = system.book_seat(movie, seat)
        booking.display()

    except DuplicateSeatException as e:
        print("Error:", e)


# Q1: Movie Details
print("Movie ID:", movie.movie_id)
print("Movie Name:", movie.movie_name)
print("Ticket Price:", movie.ticket_price)


# Q2, Q3: Create Booking and Book Seats
print("\n--- Ticket Booking ---")

t1 = threading.Thread(target=process_booking, args=(1,))
t2 = threading.Thread(target=process_booking, args=(2,))
t3 = threading.Thread(target=process_booking, args=(1,))


# Q8: Multithreading
t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()


# Q4: Getter and Setter
print("\n--- Getter and Setter ---")

if system.bookings:
    booking = system.bookings[0]

    booking.set_seats(3)

    print("Number of Seats:", booking.get_seats())


# Q10: Custom Exception for Cancellation
print("\n--- Ticket Cancellation ---")

try:
    system.cancel_ticket(99999)

except InvalidCancellationException as e:
    print("Error:", e)


# Successful Cancellation
try:
    if system.bookings:
        system.cancel_ticket(system.bookings[0].booking_number)

except InvalidCancellationException as e:
    print("Error:", e)