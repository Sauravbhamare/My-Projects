from django import forms
from django.core.validators import RegexValidator

from .models import Customer, Vehicle


class RegisterForm(forms.Form):
    name = forms.CharField(max_length=100)
    phone = forms.CharField(
        min_length=10,
        max_length=10,
        validators=[RegexValidator(r"^\d{10}$", "Enter exactly 10 digits, numbers only.")],
        widget=forms.TextInput(attrs={
            "maxlength": "10",
            "inputmode": "numeric",
            "placeholder": "10-digit mobile number",
            "oninput": "this.value = this.value.replace(/\\D/g, '')",
        }),
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={"placeholder": "name@example.com"}),
    )
    password = forms.CharField(widget=forms.PasswordInput, min_length=4)

    def save(self):
        c = Customer(
            name=self.cleaned_data["name"],
            phone=self.cleaned_data["phone"],
            email=self.cleaned_data["email"],
        )
        c.set_password(self.cleaned_data["password"])
        c.save()
        return c


class CustomerLoginForm(forms.Form):
    customer_id = forms.CharField(label="Customer ID")
    password = forms.CharField(widget=forms.PasswordInput)


class VehicleForm(forms.ModelForm):
    class Meta:
        model = Vehicle
        fields = ["vehicle_id", "brand", "vtype", "color", "price_per_day"]
        labels = {"price_per_day": "Rent per day"}


class RentForm(forms.Form):
    days = forms.IntegerField(min_value=1, max_value=365, label="Number of days")
