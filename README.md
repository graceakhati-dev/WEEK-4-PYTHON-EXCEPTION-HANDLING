# Travel Agency File Handling System - Python Assignment

## 📘 Description
This project is my **Week 4 Assignment** for the Software Development course.  
It demonstrates **File Handling** and **Exception Handling** in Python using a pretend **Travel Agency** system.

The program:
- **Opens** a file with travel bookings
- **Reads** the bookings line by line
- **Processes** each booking by adding a confirmation message
- **Writes** the confirmed bookings into a new file
- **Handles errors** if the file doesn’t exist or can’t be opened

---

## 🚀 How the Program Works
1. Run the program:
   ```bash
   python agency.py
Enter the filename (example: trips.txt).

The program will:

Read destinations from trips.txt

Add confirmation messages

Save results into confirmed_trips.txt

Handle errors gracefully

🛠️ Example
Input file: trips.txt

Nairobi - Paris
Mombasa - Dubai
Kisumu - London
Nakuru - Cape Town

Output file: confirmed_trips.txt

Booking Confirmed: Nairobi - Paris
Booking Confirmed: Mombasa - Dubai
Booking Confirmed: Kisumu - London
Booking Confirmed: Nakuru - Cape Town

📏 Module Concepts Covered
Opening files with open("filename", "mode")

Reading with .readlines()

Writing with .writelines()

Using with for automatic closing

Error handling with:

try

except

finally

🎉 Learning Outcomes
By completing this project, I learned to:

Manage files in Python (open, read, write, close)

Use with to handle files safely

Handle errors with try-except-finally

Apply theory in a fun, practical project (pretend Travel Agency)