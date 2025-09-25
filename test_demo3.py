import pytest

@pytest.mark.sanity
def test_second_method(setup):
    print("This is actual Test Case. Will be executed After Setup Method.")

# @pytest.fixture
# def setup():
#     print("This will be executed at the beginning. Setup Method.")
#     yield
#     print("This will be executed at the Ending. Teardown Methods")

# This fixture will run first(Like test setup). Then the above method will be called because the first one is extended from the fixture.

# I have defined this fixture methods in the conftest file, so I am commenting them here.



# Here i am writing one more example for the conftest.
@pytest.mark.smoke
def test_demo(main_method):
    print("Main Method")


# I have created another fixture method in the conftest file, I have used that in the above function.


