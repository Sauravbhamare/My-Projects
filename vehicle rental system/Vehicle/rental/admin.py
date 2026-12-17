from django.contrib import admin

from .models import Customer, Rental, Vehicle

admin.site.register(Vehicle)
admin.site.register(Rental)


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ("customer_id", "name", "phone", "email")
    exclude = ("password",)
