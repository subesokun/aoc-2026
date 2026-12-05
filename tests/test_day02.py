import unittest

from src.day02 import __main__


class TestDay02(unittest.TestCase):

    def test_part1_programm_1(self):
        program = "roygbv"
        expected_distance = 11
        distance = __main__.calculate_distance(program)
        self.assertEqual(distance, expected_distance)

    def test_part1_programm_2(self):
        program = "vbgyor"
        expected_distance = 30
        distance = __main__.calculate_distance(program)
        self.assertEqual(distance, expected_distance)

    def test_part1_programm_3(self):
        program = "vvvvvv"
        expected_distance = 35
        distance = __main__.calculate_distance(program)
        self.assertEqual(distance, expected_distance)

    def test_part2_programm_1(self):
        program = "vrvbvg"
        expected_optimized_program = "rvvvbg"
        expected_distance = 33
        optimized_program = __main__.optimize_program(program)
        distance = __main__.calculate_distance(optimized_program)
        self.assertEqual(optimized_program, expected_optimized_program)
        self.assertEqual(distance, expected_distance)

    def test_part2_programm_2(self):
        program = "groovyyoyo"
        expected_distance = 55
        optimized_program = __main__.optimize_program(program)
        distance = __main__.calculate_distance(optimized_program)
        self.assertEqual(distance, expected_distance)

    def test_part2_programm_3(self):
        program = "roygbvroygbvroygbv"
        expected_distance = 103
        optimized_program = __main__.optimize_program(program)
        distance = __main__.calculate_distance(optimized_program)
        self.assertEqual(distance, expected_distance)        

if __name__ == '__main__':
    unittest.main()