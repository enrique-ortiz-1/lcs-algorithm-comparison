import unittest

from algorithms.recursive import lcs_recursive
from algorithms.hirschberg import lcs_hirschberg
from algorithms.dynamic_programming import lcs_dynamic


class TestLCS(unittest.TestCase):

    algorithms = {
        "Direct Recursion": lcs_recursive,
        "Hirschberg": lcs_hirschberg,
        "Dynamic Programming": lcs_dynamic,
    }

    def check_lcs(self, sequence_a, sequence_b, expected_length):
        """Validate the length and correctness of each LCS result."""

        for name, algorithm in self.algorithms.items():
            with self.subTest(algorithm=name):
                result = algorithm(sequence_a, sequence_b)

                self.assertEqual(len(result), expected_length)
                self.assertTrue(self.is_subsequence(result, sequence_a))
                self.assertTrue(self.is_subsequence(result, sequence_b))

    @staticmethod
    def is_subsequence(subsequence, sequence):
        """Check whether a sequence contains the given subsequence."""

        iterator = iter(sequence)
        return all(char in iterator for char in subsequence)

    def test_identical_sequences(self):
        self.check_lcs("ABC", "ABC", 3)

    def test_no_common_elements(self):
        self.check_lcs("ABC", "DEF", 0)

    def test_partial_match(self):
        self.check_lcs("ABCDE", "ACE", 3)

    def test_empty_first_sequence(self):
        self.check_lcs("", "ABC", 0)

    def test_empty_second_sequence(self):
        self.check_lcs("ABC", "", 0)

    def test_both_sequences_empty(self):
        self.check_lcs("", "", 0)

    def test_repeated_characters(self):
        self.check_lcs("AAAA", "AA", 2)

    def test_multiple_optimal_solutions(self):
        self.check_lcs("ABC", "BAC", 2)

    def test_different_lengths(self):
        self.check_lcs("ABCDEFG", "BD", 2)

    def test_standard_example(self):
        self.check_lcs("ABCDGH", "AEDFHR", 3)


if __name__ == "__main__":
    unittest.main()