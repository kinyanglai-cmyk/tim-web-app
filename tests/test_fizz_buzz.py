from fizz_buzz import fizz_buzz

def test_numbers():
    assert fizz_buzz(1) == "1"
    assert fizz_buzz(2) == "2"

def test_fizz():
    assert fizz_buzz(3) == "Fizz"
    assert fizz_buzz(6) == "Fizz"

def test_buzz():
    assert fizz_buzz(5) == "Buzz"
    assert fizz_buzz(10) == "Buzz"

def test_fizz_buzz():
    assert fizz_buzz(15) == "FizzBuzz"
    assert fizz_buzz(30) == "FizzBuzz"
