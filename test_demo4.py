import pytest


# In this script I am going to write multiple test cases. Instead of passing fixture to all the test cases I am creating a class and passing the
# fixture to the class.

@pytest.mark.smoke
@pytest.mark.usefixtures("main_method")
class TestExample:

    def test_method1(self):
        print("First Test Method")

    def test_method2(self):
        print("Second Test Method")

    def test_method3(self):
        print("Third Test Method")


@pytest.mark.regression
@pytest.mark.usefixtures("main_method")
class TestSecondTest:

    def test_another_method1(self):
        print("New Method")

# Here for my class I had marked it as a smoke, and also it is using the fixtures. And the fixture scope is defined for the class only.

