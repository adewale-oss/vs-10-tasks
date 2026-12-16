import csv

from django.db import transaction

from inventory.models import Product


def read_rows(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


@transaction.atomic
def import_rows(rows):
    """Replace stock with the rows from the warehouse sheet."""
    Product.objects.all().delete()
    for row in rows:
        sku = row["sku"].strip()
        quantity = int(row["quantity"])
        product, _ = Product.objects.get_or_create(
            sku=sku, defaults={"name": row["name"].strip()}
        )
        product.quantity += quantity
        product.save()
    return Product.objects.count()
