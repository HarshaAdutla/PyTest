import pytest


@pytest.mark.usefixtures("dummy")
class TestExample:

    def test_my_method(self):
        print("It is just a method in the dummy class.")


@pytest.mark.usefixtures("dummy")
def test_example_method():
    print("This is a Dummy Function.")