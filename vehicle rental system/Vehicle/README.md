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
<img width="1920" height="1080" alt="01-home" src="https://github.com/user-attachments/assets/a08d9bec-82ec-4746-a78b-e8633398499c" />

<img width="1920" height="1080" alt="02-home" src="https://github.com/user-attachments/assets/4fe14366-4c5d-4ee7-8563-e0380e7be2cb" />

<img width="1920" height="1080" alt="03-customer_registration" src="https://github.com/user-attachments/assets/08e88070-80b0-4bb4-87c6-0b16c9b4e12c" />

<img width="1920" height="1080" alt="04-customer_login" src="https://github.com/user-attachments/assets/de393a14-ca31-4dd3-8dde-ce42b4f092bb" />

<img width="1920" height="1080" alt="05-available_vehicles" src="https://github.com/user-attachments/assets/7087c767-223a-44bc-a715-f19f302e2947" />

<img width="1920" height="1080" alt="06-availabe_vehicles" src="https://github.com/user-attachments/assets/903965b3-18cc-4922-9e40-80129e395da8" />

<img width="1920" height="1080" alt="07-all_vehicles" src="https://github.com/user-attachments/assets/1d975fb9-f147-48d9-bb32-6d5519767783" />

<img width="1920" height="1080" alt="08-rent_vehicle" src="https://github.com/user-attachments/assets/ef92a5df-608c-4572-b2f2-958286489b0b" />

<img width="1920" height="1080" alt="09-customer_rented_vehicles" src="https://github.com/user-attachments/assets/0b31bd80-d694-4fa6-87db-e91c43422b3e" />

<img width="1920" height="1080" alt="10-staff_login" src="https://github.com/user-attachments/assets/c446c572-d77d-4ded-8313-f9e1a5b89422" />

<img width="1920" height="1080" alt="11-add_vehicle" src="https://github.com/user-attachments/assets/353cc3ca-bfcd-4c31-8c44-9776b46b9a57" />

<img width="1920" height="1080" alt="12-all_vehicles" src="https://github.com/user-attachments/assets/29427e9a-2beb-4a0e-bf26-0c8cfead0706" />

<img width="1920" height="1080" alt="13-all_customers" src="https://github.com/user-attachments/assets/c6158f6c-6640-4589-919c-542c85d7a626" />

<img width="1920" height="1080" alt="14-dashboard" src="https://github.com/user-attachments/assets/27c8f8f2-213b-4dc9-b1a2-918d5b003cfe" />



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
