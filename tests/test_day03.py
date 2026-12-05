import unittest

from src.day03 import __main__


class TestDay03(unittest.TestCase):

    def test_squares_1(self):
        expected_squares = [
            # ##
            # ##
            [(0,0), (0,1), (1,0), (1,1)],
        ]
        squares = __main__.get_all_squares(0, 0 , 2, True)
        self.assertEqual(squares, expected_squares)

    def test_squares_2(self):
        expected_squares = [
            # #.#
            # ...
            # #.#
            [(0,0), (0,2), (2,0), (2,2)],
            # .#.
            # #.#
            # .#.
            [(0,1), (1,2), (1,0), (2,1)]
        ]
        squares = __main__.get_all_squares(0, 0 , 3, True)
        self.assertEqual(squares, expected_squares)

    def test_squares_3(self):
        expected_squares = [
            # #...#
            # .....
            # .....
            # .....
            # #...#
            [(0,0), (0,4), (4,0), (4,4)],
            # .#...
            # ....#
            # .....
            # #....
            # ...#.
            [(0,1), (1,4), (3,0), (4,3)],
            # ..#..
            # .....
            # #...#
            # .....
            # ..#..
            [(0,2), (2,4), (2,0), (4,2)],
            # ...#.
            # #....
            # .....
            # ....#
            # .#...
            [(0,3), (3,4), (1,0), (4,1)]
        ]
        squares = __main__.get_all_squares(0, 0 , 5, True)
        self.assertEqual(squares, expected_squares)

    def test_part1_1(self):
        puzzle_map = __main__.convert_input_to_map(
            "##\n"
            "##"
        )
        expected_count = 1
        count = __main__.count_squares(puzzle_map, False)
        self.assertEqual(count, expected_count)

    def test_part1_2(self):
        puzzle_map = __main__.convert_input_to_map(
            "#...#\n"
            ".....\n"
            ".....\n"
            ".....\n"
            "#...#"
        )
        expected_count = 1
        count = __main__.count_squares(puzzle_map, False)
        self.assertEqual(count, expected_count)

    def test_part1_3(self):
        puzzle_map = __main__.convert_input_to_map(
            "#####\n"
            "#####\n"
            "#####\n"
            "#####\n"
            "#####"
        )
        expected_count = 30
        count = __main__.count_squares(puzzle_map, False)
        self.assertEqual(count, expected_count)

    def test_part2_1(self):
        puzzle_map = __main__.convert_input_to_map(
            "#..#..#\n"
            ".......\n"
            ".......\n"
            "#..#..#\n"
            ".......\n"
            ".......\n"
            "#..#..#"
        )
        expected_count = 6
        count = __main__.count_squares(puzzle_map, True)
        self.assertEqual(count, expected_count)

    def test_part2_2(self):
        puzzle_map = __main__.convert_input_to_map(
            "#.###\n"
            ".##.#\n"
            "##.##\n"
            ".#.#.\n"
            ".##.#"
        )
        expected_count = 5
        count = __main__.count_squares(puzzle_map, True)
        self.assertEqual(count, expected_count)

    def test_part2_3(self):
        puzzle_map = __main__.convert_input_to_map(
            "#######\n"
            "#######\n"
            "#######\n"
            "#######\n"
            "#######\n"
            "#######\n"
            "#######"
        )
        expected_count = 196
        count = __main__.count_squares(puzzle_map, True)
        self.assertEqual(count, expected_count)

if __name__ == '__main__':
    unittest.main()