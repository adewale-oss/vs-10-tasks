import pytest

from inventory import services
from inventory.models import Product


def row(sku, quantity, name="Item"):
    return {"sku": sku, "name": name, "quantity": quantity}


@pytest.mark.django_db
def test_new_skus_are_created():
    assert services.import_rows([row("ABC-1", "5"), row("ABC-2", "3")]) == 2


@pytest.mark.django_db
def test_blank_quantity_counts_as_zero():
    services.import_rows([row("ABC-1", "")])
    assert Product.objects.get(sku="ABC-1").quantity == 0


@pytest.mark.django_db
def test_sku_case_is_ignored():
    services.import_rows([row("ABC-1", "5"), row("abc-1", "2")])
    assert Product.objects.get(sku="ABC-1").quantity == 7
