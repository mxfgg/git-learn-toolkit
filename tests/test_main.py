"""main.py 的单元测试，学习 GitHub Actions 自动化测试的基础。"""
import os
import sys
import unittest
from unittest.mock import patch
from io import StringIO

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import main


class TestCalc(unittest.TestCase):
    """测试计算器功能。"""

    def test_add(self):
        self.assertEqual(main.calc("1+2"), 3)

    def test_priority(self):
        self.assertEqual(main.calc("1+2*3"), 7)

    def test_float(self):
        self.assertAlmostEqual(main.calc("10/4"), 2.5)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            main.calc("abc")


class TestPwd(unittest.TestCase):
    """测试密码生成功能。"""

    def test_length(self):
        self.assertEqual(len(main.pwd(16)), 16)

    def test_default(self):
        p = main.pwd()
        self.assertEqual(len(p), 12)

    def test_no_symbol(self):
        p = main.pwd(symbol=False)
        self.assertNotIn("@", p)


class TestFib(unittest.TestCase):
    """测试斐波那契数列。"""

    def test_first_five(self):
        self.assertEqual(main.fib(5), [0, 1, 1, 2, 3])

    def test_zero(self):
        self.assertEqual(main.fib(0), [])


class TestTime(unittest.TestCase):
    """测试时间格式化。"""

    def test_format(self):
        t = main.now_time("%Y")
        self.assertEqual(len(t), 4)


class TestStat(unittest.TestCase):
    """测试文件统计。"""

    def test_stat_returns_dict(self):
        result = main.stat(".")
        self.assertIsInstance(result, dict)


class TestCLI(unittest.TestCase):
    """测试命令行入口。"""

    def test_calc_cli(self):
        with patch("sys.argv", ["main.py", "calc", "2+3"]):
            with patch("sys.stdout", new=StringIO()) as buf:
                main.main()
                self.assertEqual(buf.getvalue().strip(), "5")

    def test_fib_cli(self):
        with patch("sys.argv", ["main.py", "fib", "5"]):
            with patch("sys.stdout", new=StringIO()) as buf:
                main.main()
                self.assertEqual(buf.getvalue().strip(), "[0, 1, 1, 2, 3]")


if __name__ == "__main__":
    unittest.main()
