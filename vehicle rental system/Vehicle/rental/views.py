from functools import wraps

from django.contrib import messages
from django.contrib.auth.decorators import user_passes_test
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from .forms import CustomerLoginForm, RegisterForm, RentForm, VehicleForm
from .models import Customer, Rental, Vehicle

staff_required = user_passes_test(lambda u: u.is_active and u.is_staff, login_url="staff_login")


def customer_required(view):
    """Customer area: logged in through the session (Customer ID + password)."""
    @wraps(view)
    def wrapper(request, *args, **kwargs):
        pk = request.session.get("customer_pk")
        if not pk:
            return redirect("login")
        try:
            request.customer = Customer.objects.get(pk=pk)
        except Customer.DoesNotExist:
            request.session.flush()
            return redirect("login")
        return view(request, *args, **kwargs)
    return wrapper


# ---------- public ----------
def home(request):
    return render(request, "rental/home.html")


def register(request):
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        c = form.save()
        messages.success(request, f"Registration successful. Your Customer ID is {c.customer_id}. Use it to log in.")
        return redirect("login")
    return render(request, "rental/form.html", {"form": form, "title": "Create an account", "button": "Register"})


def customer_login(request):
    form = CustomerLoginForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        c = Customer.objects.filter(customer_id=form.cleaned_data["customer_id"].strip()).first()
        if c and c.check_password(form.cleaned_data["password"]):
            request.session.cycle_key()
            request.session["customer_pk"] = c.pk
            request.session["customer_name"] = c.name
            return redirect("vehicles")
        messages.error(request, "Invalid Customer ID or password.")
    return render(request, "rental/form.html", {"form": form, "title": "Customer login", "button": "Log in"})


@require_POST
def customer_logout(request):
    request.session.flush()
    return redirect("home")


# ---------- customer ----------
@customer_required
def vehicles(request):
    vtype = request.GET.get("type", "")
    qs = Vehicle.objects.filter(status=Vehicle.Status.AVAILABLE)
    if vtype in Vehicle.Type.values:
        qs = qs.filter(vtype=vtype)
    return render(request, "rental/vehicles.html", {"vehicles": qs, "types": Vehicle.Type.values, "selected": vtype})


@customer_required
def rent(request, pk):
    vehicle = get_object_or_404(Vehicle, pk=pk)
    form = RentForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        with transaction.atomic():
            vehicle = Vehicle.objects.select_for_update().get(pk=pk)
            if vehicle.status == Vehicle.Status.RENTED:
                messages.error(request, "That vehicle has just been rented by someone else.")
                return redirect("vehicles")
            days = form.cleaned_data["days"]
            total = vehicle.calculate_cost(days)
            Rental.objects.create(vehicle=vehicle, customer=request.customer, days=days, total_cost=total)
            vehicle.status = Vehicle.Status.RENTED
            vehicle.save(update_fields=["status"])
        messages.success(request, f"Vehicle rented. Total cost: {total}")
        return redirect("my_rentals")
    return render(request, "rental/rent.html", {"vehicle": vehicle, "form": form})


@customer_required
def my_rentals(request):
    rentals = request.customer.rentals.select_related("vehicle")
    return render(request, "rental/my_rentals.html", {"rentals": rentals})


@customer_required
@require_POST
def return_vehicle(request, pk):
    with transaction.atomic():
        rental = get_object_or_404(Rental, pk=pk, customer=request.customer, returned_at__isnull=True)
        rental.returned_at = timezone.now()
        rental.save(update_fields=["returned_at"])
        rental.vehicle.status = Vehicle.Status.AVAILABLE
        rental.vehicle.save(update_fields=["status"])
    messages.success(request, "Vehicle returned.")
    return redirect("my_rentals")


# ---------- staff (replaces the console admin menu) ----------
@staff_required
def manage_home(request):
    return render(request, "rental/manage_home.html", {
        "vehicle_count": Vehicle.objects.count(),
        "rented_count": Vehicle.objects.filter(status=Vehicle.Status.RENTED).count(),
        "customer_count": Customer.objects.count(),
    })


@staff_required
def manage_vehicles(request):
    return render(request, "rental/manage_vehicles.html", {"vehicles": Vehicle.objects.all()})


@staff_required
def add_vehicle(request):
    form = VehicleForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Vehicle added.")
        return redirect("manage_vehicles")
    return render(request, "rental/form.html", {"form": form, "title": "Add vehicle", "button": "Add vehicle"})


@staff_required
def delete_vehicle(request, pk):
    vehicle = get_object_or_404(Vehicle, pk=pk)
    if request.method == "POST":
        vehicle.delete()
        messages.success(request, "Vehicle deleted.")
        return redirect("manage_vehicles")
    return render(request, "rental/confirm_delete.html", {"what": str(vehicle), "back": "manage_vehicles"})


@staff_required
def manage_customers(request):
    return render(request, "rental/manage_customers.html", {"customers": Customer.objects.all()})


@staff_required
def delete_customer(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    if request.method == "POST":
        with transaction.atomic():
            # free any vehicles this customer still holds
            Vehicle.objects.filter(rentals__customer=customer, rentals__returned_at__isnull=True).update(
                status=Vehicle.Status.AVAILABLE
            )
            customer.delete()
        messages.success(request, "Customer deleted.")
        return redirect("manage_customers")
    return render(request, "rental/confirm_delete.html", {"what": str(customer), "back": "manage_customers"})
