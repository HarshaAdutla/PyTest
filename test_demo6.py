# Parameterizing the fixtures.

# I have defined a new fixture in the conftest to do the parameterizing the fixture.

# Here I am not using any class.



def test_cross_browser(multi_browser):
    print(multi_browser[0])


