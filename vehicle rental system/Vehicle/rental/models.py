from decimal import Decimal

from django.contrib.auth.hashers import check_password, make_password
from django.db import models


class Customer(models.Model):
    customer_id = models.CharField(max_length=20, unique=True, editable=False)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    password = models.CharField(max_length=128)  # always stored hashed

    class Meta:
        ordering = ["customer_id"]

    def __str__(self):
        return f"{self.customer_id} - {self.name}"

    @staticmethod
    def next_customer_id():
        """CUST100, CUST101, ... (same scheme as the console version)."""
        nums = [
            int(c[4:])
            for c in Customer.objects.values_list("customer_id", flat=True)
            if c[4:].isdigit()
        ]
        return f"CUST{max(nums) + 1 if nums else 100}"

    def save(self, *args, **kwargs):
        if not self.customer_id:
            self.customer_id = self.next_customer_id()
        super().save(*args, **kwargs)

    def set_password(self, raw):
        self.password = make_password(raw)

    def check_password(self, raw):
        return check_password(raw, self.password)


class Vehicle(models.Model):
    class Type(models.TextChoices):
        CAR = "Car"
        BIKE = "Bike"
        TRUCK = "Truck"

    class Status(models.TextChoices):
        AVAILABLE = "Available"
        RENTED = "Rented"

    vehicle_id = models.CharField("Vehicle ID", max_length=20, unique=True)
    brand = models.CharField(max_length=50)
    vtype = models.CharField("Type", max_length=10, choices=Type.choices)
    color = models.CharField(max_length=30)
    price_per_day = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.AVAILABLE)

    class Meta:
        ordering = ["vehicle_id"]

    def __str__(self):
        return f"{self.vehicle_id} - {self.brand} ({self.vtype})"

    def calculate_cost(self, days):
        """Replaces calcost() from the Car/Bike/Truck subclasses (all used price * days)."""
        return self.price_per_day * Decimal(days)

    @property
    def current_rental(self):
        return self.rentals.filter(returned_at__isnull=True).select_related("customer").first()


class Rental(models.Model):
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, related_name="rentals")
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name="rentals")
    days = models.PositiveIntegerField()
    total_cost = models.DecimalField(max_digits=12, decimal_places=2)
    rented_at = models.DateTimeField(auto_now_add=True)
    returned_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["-rented_at"]

    def __str__(self):
        return f"{self.vehicle.vehicle_id} -> {self.customer.customer_id} ({self.days}d)"

    @property
    def is_active(self):
        return self.returned_at is None
