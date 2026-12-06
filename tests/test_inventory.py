import pytest

from app.inventory import add_stock, low_stock, remove_stock


@pytest.mark.core
def test_add_stock_existing_item():
    stock = {"pen": 5}
    assert add_stock(stock, "pen", 3) == {"pen": 8}


@pytest.mark.core
def test_add_stock_new_item():
    stock = {}
    assert add_stock(stock, "book", 4) == {"book": 4}


@pytest.mark.core
def test_remove_stock():
    stock = {"pen": 5}
    assert remove_stock(stock, "pen", 2) == {"pen": 3}


def test_remove_more_than_held_raises():
    with pytest.raises(ValueError):
        remove_stock({"pen": 2}, "pen", 3)


def test_remove_missing_item_raises():
    with pytest.raises(ValueError):
        remove_stock({}, "pen", 1)


def test_low_stock():
    stock = {"pen": 2, "book": 10, "eraser": 0}
    assert low_stock(stock, 2) == {"pen": 2, "eraser": 0}


def test_remove_to_zero_keeps_item():
    stock = {"pen": 2}
    assert remove_stock(stock, "pen", 2) == {"pen": 0}


def test_add_negative_quantity_raises():
    with pytest.raises(ValueError):
        add_stock({"pen": 2}, "pen", -1)


def test_remove_negative_quantity_raises():
    with pytest.raises(ValueError):
        remove_stock({"pen": 2}, "pen", -1)


def test_temporary_jenkins_failure_evidence():
    assert False, "Intentional Jenkins evidence failure"
