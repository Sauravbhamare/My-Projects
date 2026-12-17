from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("register/", views.register, name="register"),
    path("login/", views.customer_login, name="login"),
    path("logout/", views.customer_logout, name="logout"),
    path("vehicles/", views.vehicles, name="vehicles"),
    path("vehicles/<int:pk>/rent/", views.rent, name="rent"),
    path("my-rentals/", views.my_rentals, name="my_rentals"),
    path("my-rentals/<int:pk>/return/", views.return_vehicle, name="return_vehicle"),
    # staff
    path("staff/login/", auth_views.LoginView.as_view(template_name="rental/staff_login.html"), name="staff_login"),
    path("staff/logout/", auth_views.LogoutView.as_view(next_page="home"), name="staff_logout"),
    path("manage/", views.manage_home, name="manage_home"),
    path("manage/vehicles/", views.manage_vehicles, name="manage_vehicles"),
    path("manage/vehicles/add/", views.add_vehicle, name="add_vehicle"),
    path("manage/vehicles/<int:pk>/delete/", views.delete_vehicle, name="delete_vehicle"),
    path("manage/customers/", views.manage_customers, name="manage_customers"),
    path("manage/customers/<int:pk>/delete/", views.delete_customer, name="delete_customer"),
]
