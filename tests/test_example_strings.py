import pytest
from faker import Faker

from core.exceptions.lesson_11 import IsAdultFuncError
from tests.base_test_suite_model import BaseTestSuiteHigh

fake = Faker()


class TestSuiteStringsExamples(BaseTestSuiteHigh):
    """
    Test Suite to ensure that all example strings passed to
    """
    @pytest.mark.smoke
    def test_assert_bool(self):
        """
        Test bool assertion string
        """
        assert bool(fake.word())

    @pytest.mark.smoke
    def test_string_is_upper(self):
        """
        Test StringIsUpper
        """
        print("Preparing test data - string")
        test_str = "BOHDAN9"
        print(f"Making compare expected result to actual")
        assert test_str.upper() == "BOHDAN9"

    def test_multiplication_numbers_str(self):
        """
        Test Multiplication
        """
        a = "4"
        b = "5"
        with pytest.raises(TypeError):
            a * b == 20

    @pytest.mark.skip(reason="Not really convenient construction")
    def test_raises_raw(self):
        a = 5
        b = 0
        try:
            a / b == 20
        except TypeError:
            pass
        except BaseException:
            raise AssertionError("Another exception expected")
        else:
            raise AssertionError("No any exception raised")

    def test_strings_concatenation(self):
        a = "string_1"
        b = "string_2"
        assert a + b == "string_1string_2"