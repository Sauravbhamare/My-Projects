# RentWheels — Vehicle Rental System

A Django web application for renting cars, bikes and trucks by the day, with separate customer and staff modules.

## Features

**Customers**
- Register and log in with session-based authentication (passwords are stored hashed)
- Browse available vehicles and filter by type (Car, Bike, Truck)
- Rent a vehicle for a chosen number of days with an automatic total cost
- View rental history and return vehicles from the My Rentals page

**Staff**
- Dashboard with counts of vehicles, rented vehicles and customers
- Add and delete vehicles, and see who has rented each one
- View and manage registered customers

**Engineering**
- Django ORM models (Vehicle, Customer, Rental) on a MySQL database
- Atomic transactions to prevent double-booking
- Responsive layout built with HTML and CSS

## Tech Stack

Python, Django, MySQL, Django ORM, HTML, CSS

## Screenshots

![Home page](screenshots/01-home.png)
![Available vehicles](screenshots/02-vehicles.png)
![My rentals](screenshots/04-my-rentals.png)
![Staff dashboard](screenshots/05-dashboard.png)

## How to Run Locally

1. Install Python 3 and MySQL.
2. Clone or download this repository and open the folder that contains `manage.py`.
3. Create and activate a virtual environment:
   ```
   python -m venv venv
   venv\Scripts\activate
   ```
4. Install the dependencies:
   ```
   pip install -r requirements.txt
   ```
5. In MySQL, create the database:
   ```
   CREATE DATABASE vehicle_rental;
   ```
6. Open `vehicle_rental/settings.py` and set your own MySQL password in the `DATABASES` section.
7. Create the tables and a staff account:
   ```
   python manage.py migrate
   python manage.py createsuperuser
   ```
8. Start the server:
   ```
   python manage.py runserver
   ```
9. Open http://127.0.0.1:8000/ for customers, and http://127.0.0.1:8000/staff/login for staff (use the account from step 7).

## Author

Saurav Bhamare — [LinkedIn](https://www.linkedin.com/in/saurav-bhamare-715773290/) | [GitHub](https://github.com/Sauravbhamare)
