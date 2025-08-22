"""
Week 4 Assignment - File Handling & Exception Handling
Theme: Travel Agency
"""

# Ask the user for the filename
filename = input("Enter the file with travel bookings (e.g., trips.txt): ")

try:
    # --- Opening & Reading Files ---
    with open(filename, "r") as infile:
        bookings = infile.readlines()

    # --- Modify Data ---
    confirmed_bookings = []
    for booking in bookings:
        booking = booking.strip()  # remove spaces/newlines
        confirmed_bookings.append(f"Booking Confirmed: {booking}\n")

    # --- Writing to a File ---
    with open("confirmed_trips.txt", "w") as outfile:
        outfile.writelines(confirmed_bookings)

    print("All bookings confirmed! Check confirmed_trips.txt")

# --- Exception Handling ---
except FileNotFoundError:
    print("File not found. Please check the filename and try again.")
except PermissionError:
    print("You don’t have permission to read this file.")
except Exception as e:
    print("Something went wrong:", e)
finally:
    print("Program finished. (Files closed automatically with 'with')")
