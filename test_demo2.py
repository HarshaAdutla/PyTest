import pytest


@pytest.mark.xfail
def test_first_method():
    num = 3
    assert num == 7, "Numbers Didn't matched."
    print("First Method From Second Script")

@pytest.mark.smoke
def test_second_method():
    print("Second Method From Second Script")


