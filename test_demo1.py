# In Pytest we have some naming rules.
# All pytest files should start or end with test_ or _test.(test_demo.py or demo_test.py)
# All code should be written inside the function no code will be allowed in the script other than the functions.
# We can write the code outside any function, but it is not recommended.
# So if we are writing any code in the pytest files we need to write inside the functions.
# Function name should also start with test_
# We have to run the pytest scripts using terminal or command line.
import pytest


# In PyTestDemo each function/method will be treated as a test case. So if we define two functions/methods in a script that means it has two testcases.
# 'py.test' this will run all the pytest test cases In the folder.
# In Pytest by default console outputs won't be displayed. Means if we pput any print statements those won't be displayed in the console.
# To see output in the console we need to put -s to the command. And also '-v' to the command to view which test case executed and which ine is failed.
# It means the command look like this, 'py.test -v -s'

# If we define two functions/methods with same name then in the console print statements won't display the first output.
# It will override the first function's output and prints the second functions output.

# Chek the introduction.txt for the notes all about the markings and flags.
@pytest.mark.skip
def test_first_method():
     message = 'Hello'
     assert message == "Namaste", "Strings Didn't Matched."

@pytest.mark.smoke
def test_second_method():
    print("It Is Second Method")
