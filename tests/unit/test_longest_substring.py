import pytest
import json
from pathlib import Path
import random

from src.longest_substring.longest_substring import LongestSubstring

DATA_FILE = Path(__file__).parents[2] /"data"/"longest_substring"/"longest_substring.json"
TEST_DATA = json.loads(DATA_FILE.read_text(encoding="utf-8"))
IDs = [repr(tc["input"]) for tc in TEST_DATA]

@pytest.fixture
def longest_substring_instance():
  return LongestSubstring()

@pytest.mark.parametrize("test_case", TEST_DATA, ids = IDs)
def test_length_of_longest_substring_double_looping(longest_substring_instance, test_case):
  input_string = test_case["input"]
  expected_output = test_case["expected"]
  assert longest_substring_instance.length_of_longest_substring_double_looping(input_string) == expected_output

@pytest.mark.parametrize("test_case", TEST_DATA, ids=IDs)
def test_length_of_longest_substring(longest_substring_instance, test_case):
  assert longest_substring_instance.length_of_longest_substring(test_case["input"]) == test_case["expected"]

@pytest.mark.parametrize("seed", range(10))
def test_both_approaches_result_complements(longest_substring_instance, seed):
  random_generator = random.Random(seed)
  text = "".join(random_generator.choice("abc ") for _ in range(random_generator.randint(0,20)))
  assert longest_substring_instance.length_of_longest_substring_double_looping(text) == longest_substring_instance.length_of_longest_substring(text)