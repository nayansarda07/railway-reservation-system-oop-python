# 🚆 Railway Reservation System (OOP in Python)

## 📌 Overview

This project is a **Railway Reservation System** implemented in **Python** using **Object-Oriented Programming (OOP)** principles.

The system simulates how railway ticket booking and cancellation work by managing:

* Confirmed Tickets
* RAC (Reservation Against Cancellation)
* Waiting List
* Ticket Cancellation
* Automatic Passenger Promotion

The goal of this project is to demonstrate strong understanding of **classes, objects, encapsulation, composition, and interaction between multiple entities** in a real-world application.

---

# ✨ Features

* Book railway tickets
* Cancel booked tickets
* Automatic seat allocation
* RAC allocation when confirmed seats are unavailable
* Waiting list allocation when both confirmed and RAC are full
* Automatic passenger promotion after cancellation
* Separate management of Confirmed, RAC, and Waiting passengers

---

# 🏗️ Class Design

## Passenger

Represents a passenger travelling on a train.

### Responsibilities

* Book ticket
* Cancel ticket
* Check ticket status

### Attributes

* Passenger ID
* Passenger Name
* Source Station
* Destination Station
* Train
* Ticket Status

---

## Train

Represents a train.

### Responsibilities

* Maintain coaches
* Allocate confirmed seats
* Allocate RAC seats
* Allocate waiting list

### Attributes

* Train Number
* Train Name
* List of Coaches

---

## Coach

Represents a coach inside a train.

### Responsibilities

* Store seat information
* Track available confirmed seats
* Track available RAC seats

### Attributes

* Coach Number
* Total Seats
* Total RAC Seats
* Available Seats
* Available RAC Seats

---

## Seat

Represents an individual seat.

### Attributes

* Seat Number

---

## Ticket

Represents a booked ticket.

### Responsibilities

* Store booking details
* Cancel ticket
* Promote RAC/Waiting passengers after cancellation

### Contains

* Ticket ID
* Passenger
* Train
* Coach
* Seat
* Ticket Type

---

## Railway Clerk

Acts as the booking officer.

### Responsibilities

* Print tickets
* Process cancellations

---

## Railway System

Acts as the central reservation database.

### Maintains

* Confirmed Passenger List
* RAC Passenger List
* Waiting Passenger List

---

# 🔄 Booking Flow

```
Passenger
     │
     ▼
Railway Clerk
     │
     ▼
Train
     │
     ├── Confirmed Seat Available
     │        ▼
     │   Confirm Ticket
     │
     ├── RAC Available
     │        ▼
     │     RAC Ticket
     │
     └── Otherwise
              ▼
         Waiting List
```

---

# ❌ Cancellation Flow

```
Passenger Cancels Ticket
            │
            ▼
Seat Becomes Free
            │
            ▼
Promote RAC Passenger
            │
            ▼
Promote Waiting Passenger
```

---

# 🧠 OOP Concepts Used

* ✅ Classes & Objects
* ✅ Encapsulation
* ✅ Composition
* ✅ Object Collaboration
* ✅ Constructors
* ✅ Properties (Getter & Setter)
* ✅ Exception Handling
* ✅ Method Abstraction

---

# 📂 Project Structure

```
Railway Reservation System

├── Passenger
├── Train
├── Coach
├── Seat
├── Ticket
├── RailwayClerk
├── RailwaySystem
└── Main Driver Code
```

---

# 🚀 Sample Usage

```python
staff = RailwayClerk("C2526", "Shyam")
manager = RailwaySystem()

t1 = Train("101281", "Shatabdi Express")
c1 = Coach("S1", 72, 8)

t1.no_of_coaches.append(c1)

p1 = Passenger(
    "P101",
    "Ram",
    "Raipur",
    "Durg",
    t1
)

ticket = p1.book_ticket(staff, t1, 2, manager)

manager.get_list("confirm")

p1.cancel_ticket(staff, ticket, 2, manager)
```

---

# 🛠️ Technologies Used

* Python 3
* Object-Oriented Programming

---

# 📈 Future Improvements

* Generate unique Ticket IDs
* Automatic seat numbering
* Multiple train support
* Fare calculation
* Date of journey
* PNR generation
* Different coach types (Sleeper, AC, General)
* Persistent database (SQLite/MySQL)
* Command Line Interface (CLI)
* Graphical User Interface (Tkinter/PyQt)
* Unit testing

---

# 🎯 Learning Outcomes

This project helped in understanding:

* Designing large OOP systems
* Breaking a real-world problem into multiple classes
* Managing object interactions
* Applying encapsulation effectively
* Building maintainable and modular Python code

---

# 📜 License

This project is created for educational purposes to practice Object-Oriented Programming concepts in Python.
