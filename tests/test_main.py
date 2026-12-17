import pytest
from app.main import calculate_total, apply_discount, create_task

def test_calculate_total():
    assert calculate_total(100,3) == 300

def test_apply_discount():
    assert apply_discount(1000,10) == 900

def test_create_task():
    task = create_task("Learn CI/CD","Practice GitHub Actions")
    assert task["title"]=="Learn CI/CD"
    assert task["completed"] is False

def test_negative_price():
    with pytest.raises(ValueError):
        calculate_total(-100,2)

def test_invalid_discount():
    with pytest.raises(ValueError):
        apply_discount(1000,150)

def test_empty_task_title():
    with pytest.raises(ValueError):
        create_task(" ")