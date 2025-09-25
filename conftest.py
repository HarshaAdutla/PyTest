import pytest


@pytest.fixture
def setup():
    print("This will be executed First, Setup Method.")
    yield
    print("This will be executed Last, Teardown Method.")


@pytest.fixture(scope="class")
def main_method():
    print("******* Conftest. Test Setup. *******")
    yield
    print("******* Conftest. Test Teardown. *******")



@pytest.fixture(scope="class")
def dummy():
    print("Dummy Fixture.")
    yield
    print("Dummy Fixture executed.")


@pytest.fixture()
def data_load():
    print("Data Loading From the Fixture.")
    return ["Harsha", "Reddy"], "Namaste"


@pytest.fixture(params=[("Chrome", "Harsha"), ("Firefox", "Vardhan"), ("Reddy",)])
def multi_browser(request):
    return request.param

