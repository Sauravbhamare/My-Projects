# Vehicle Rental System (Django)

## Setup
```
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser        # this is your admin/staff login
python manage.py import_legacy .        # optional: import old customer_data.txt / vehicle_data.txt from a folder
python manage.py runserver
```

- Customers: http://127.0.0.1:8000/  (register, log in with Customer ID + password)
- Staff: http://127.0.0.1:8000/staff/login/  (dashboard at /manage/)
- Django admin: http://127.0.0.1:8000/admin/

## Console -> Django mapping
| Console | Django |
|---|---|
| vehicle.py, car.py, bike.py, truck.py | `Vehicle` model with a `vtype` field and `calculate_cost()` |
| customer.py | `Customer` model (passwords hashed) |
| text file rent info (CUSTOMER_ID, DAYS, TOTAL on the vehicle line) | `Rental` model (also keeps rental history) |
| vehiclemanage.py / customermanage.py | `rental/views.py` + `forms.py` |
| main.py menus | `rental/urls.py` + templates |
| hard-coded admin / 1234 | Django staff user (`createsuperuser`) |
