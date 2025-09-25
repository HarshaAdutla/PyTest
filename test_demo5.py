import pytest


# We used the fixtures so far but those fixtures were executed before and after the executions.
# We can get the data from the fixtures too, like for a login page we need to test with multiple users so in that cases we can use the fixtures for
# data loading also.

# I have defined 'dataLoad' fixture in the conftest file. And it is returning some data, and I am capturing it in my test script.



@pytest.mark.usefixtures("data_load")
class TestDataLoad:


    def test_edit_profile(self, data_load):
        """Will retrieve the data from the fixture."""
        print(data_load)
        print(data_load[0])
        print(data_load[1])

# When we want to get the data from the fixtures we need to pass the fixture as an argument to the method.


