#scenerio: movie ticket booking system
#rules
#a person must be 18 years to watch an rate a movie
#if they are 18 years or older, check if the have  a valid ticket
#only if they have a valid ticket, and are 18yrs or older

def book_movie_ticket():
    print(" Welcome to the Movie Ticket Booking System")
    
    # Get user age
    try:
        age = int(input("Enter your age: "))
    except ValueError:
        print("Invalid input. Age must be a number.")
        return

    # Rule 1: Check age
    if age < 18:
        print("You must be at least 18 years old to watch and rate this movie.")
        return

    # Rule 2: Check for valid ticket
    ticket = input("Do you have a valid ticket? (yes/no): ").strip().lower()

    if ticket == "yes":
        print("Access granted. Enjoy the movie and feel free to rate it afterward! 🍿")
    elif ticket == "no":
        print("You need a valid ticket to watch this movie.")
    else:
        print("Invalid input. Please answer with 'yes' or 'no'.")

# Run the function
book_movie_ticket()

#Asks the user for their age and ensures it's a number.
#If the user is under 18, access is denied.
#If they are 18 or older, the system checks if they have a valid ticket.
#Only if both conditions are met, the user is allowed to watch and rate the movie.
