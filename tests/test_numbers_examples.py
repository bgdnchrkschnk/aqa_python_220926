import os
import random
import pytest

from core.helpers.helpers import get_os
from dotenv import load_dotenv

from tests.base_test_suite_model import BaseTestSuiteHigh

load_dotenv()

from faker import Faker
fake = Faker()


class TestSuiteNumbersExamples(BaseTestSuiteHigh):
    """
    Test Suite to ensure that all example tests pass.
    """
    @pytest.mark.smoke
    def test_assert_true_number(self):
        """
        Test AssertTrue
        """
        assert bool(random.randint(1, 100))

    def test_assert_false_number(self):
        """
        Test AssertFalse
        :return:
        """
        assert not bool(0)

    def test_add_numbers(self):
        """
        Test addition of two numbers
        """
        a = 5
        b = 6
        assert a + b == 11

    def test_multiplication_numbers(self):
        """
        Test Multiplication
        """
        a = 4
        b = 5
        assert a * b == 20

    @pytest.mark.xfail(reason="Not implemented yet")
    def test_fail_example_xfail(self):
        # api_client.create_user()
        x = 5
        y = 10
        if x + y != 15:
            raise AssertionError(f"Expected sum for x={x}, y={y} is 11 but actually the sum is {x+y}")

    @pytest.mark.skip(reason="skipped test  ")
    def test_fail_example_skip(self):
        x = 5
        y = 10
        if x + y != 15:
            raise AssertionError(f"Expected sum for x={x}, y={y} is 11 but actually the sum is {x+y}")

    # @pytest.mark.skipif(get_os() != "darwin", reason="Only run on macOS")
    @pytest.mark.skipif(os.getenv("ENV") != "DEV", reason="Only run on macOS")
    def test_only_macos_numbers(self):
        assert bool(random.randint(1, 100))

