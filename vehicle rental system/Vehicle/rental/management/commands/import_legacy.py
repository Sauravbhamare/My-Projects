"""Import vehicle_data.txt and customer_data.txt from the old console project.

Usage: python manage.py import_legacy path/to/folder
"""
from decimal import Decimal
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from rental.models import Customer, Rental, Vehicle


def parse(line):
    return dict(part.split(":", 1) for part in line.strip().split(",") if ":" in part)


class Command(BaseCommand):
    help = "Import customers and vehicles from the old text-file storage."

    def add_arguments(self, parser):
        parser.add_argument("folder", type=Path)

    @transaction.atomic
    def handle(self, *args, folder, **opts):
        cfile, vfile = folder / "customer_data.txt", folder / "vehicle_data.txt"
        if not cfile.exists() and not vfile.exists():
            raise CommandError("No customer_data.txt or vehicle_data.txt in that folder.")

        n_c = n_v = 0
        if cfile.exists():
            for line in filter(str.strip, cfile.read_text().splitlines()):
                r = parse(line)
                c, created = Customer.objects.get_or_create(
                    customer_id=r["CUSTOMER_ID"],
                    defaults={"name": r["NAME"], "phone": r["PHONE"], "email": r["EMAIL"]},
                )
                if created:
                    c.set_password(r["PASSWORD"])  # plain text in the old file -> hashed here
                    c.save()
                    n_c += 1

        if vfile.exists():
            for line in filter(str.strip, vfile.read_text().splitlines()):
                r = parse(line)
                v, created = Vehicle.objects.get_or_create(
                    vehicle_id=r["ID"],
                    defaults={
                        "brand": r["BRAND"], "vtype": r["TYPE"], "color": r["COLOR"],
                        "price_per_day": Decimal(r["PRICE_PER_DAY"]), "status": r.get("STATUS", "Available"),
                    },
                )
                if not created:
                    continue
                n_v += 1
                cust = Customer.objects.filter(customer_id=r.get("CUSTOMER_ID", "")).first()
                if v.status == Vehicle.Status.RENTED and cust:
                    Rental.objects.create(
                        vehicle=v, customer=cust, days=int(r["DAYS"]), total_cost=Decimal(r["TOTAL"])
                    )
                elif v.status == Vehicle.Status.RENTED:
                    v.status = Vehicle.Status.AVAILABLE
                    v.save(update_fields=["status"])

        self.stdout.write(self.style.SUCCESS(f"Imported {n_c} customers and {n_v} vehicles."))
