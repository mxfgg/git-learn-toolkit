"""多功能命令行工具箱 - 用于学习 GitHub 协作开发的示例项目。"""
import argparse
import random
import string
import os
import sys
from datetime import datetime
from pathlib import Path


def calc(expr):
    """简易安全计算器：支持 + - * / 和括号。"""
    if not expr or not all(c in string.digits + "+-*/(). " for c in expr):
        raise ValueError("仅支持数字与 + - * / ( )")
    return eval(expr, {"__builtins__": {}}, {})


def pwd(length=12, upper=True, digit=True, symbol=True):
    """生成随机密码，默认 12 位含大小写、数字、符号。"""
    pool = string.ascii_lowercase
    if upper:
        pool += string.ascii_uppercase
    if digit:
        pool += string.digits
    if symbol:
        pool += "!@#$%^&*"
    return "".join(random.choice(pool) for _ in range(length))


def stat(path="."):
    """统计目录下各类型文件数量与总大小。"""
    result = {}
    for p in Path(path).rglob("*"):
        if p.is_file():
            ext = p.suffix or "无后缀"
            result.setdefault(ext, [0, 0])
            result[ext][0] += 1
            result[ext][1] += p.stat().st_size
    return result


def game(max_num=100):
    """猜数字游戏：返回猜测次数。"""
    target = random.randint(1, max_num)
    print(f"已生成 1~{max_num} 的随机数，请输入 q 退出")
    count = 0
    while True:
        guess = input("请猜: ").strip()
        if guess.lower() == "q":
            return -1
        if not guess.isdigit():
            print("请输入数字")
            continue
        count += 1
        n = int(guess)
        if n == target:
            print(f"猜中！用了 {count} 次")
            return count
        print("大了" if n > target else "小了")


def now_time(fmt="%Y-%m-%d %H:%M:%S"):
    """返回当前格式化时间。"""
    return datetime.now().strftime(fmt)


def fib(n):
    """返回前 n 项斐波那契数列。"""
    a, b, seq = 0, 1, []
    for _ in range(n):
        seq.append(a)
        a, b = b, a + b
    return seq



def reverse(s):
    """返回字符串反转结果。"""
    return s[::-1]









def main():
    """命令行入口，通过子命令调用各功能。"""
    parser = argparse.ArgumentParser(description="GitHub 学习工具箱")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_calc = sub.add_parser("calc", help="计算器")
    p_calc.add_argument("expr", help="表达式，如 '1+2*3'")

    p_pwd = sub.add_parser("pwd", help="生成密码")
    p_pwd.add_argument("-n", type=int, default=12, help="长度")

    sub.add_parser("stat", help="统计当前目录文件")
    sub.add_parser("time", help="显示当前时间")

    p_game = sub.add_parser("game", help="猜数字游戏")
    p_game.add_argument("-m", type=int, default=100, help="最大数")

    p_fib = sub.add_parser("fib", help="斐波那契数列")
    p_fib.add_argument("n", type=int, help="项数")

    p_rev = sub.add_parser("reverse", help="字符串反转")
    p_rev.add_argument("text", help="要反转的文本")


    args = parser.parse_args()

    if args.cmd == "calc":
        print(calc(args.expr))
    elif args.cmd == "pwd":
        print(pwd(args.n))
    elif args.cmd == "stat":
        for ext, (cnt, size) in stat().items():
            print(f"{ext:10} {cnt:4} 个  {size/1024:8.1f} KB")
    elif args.cmd == "time":
        print(now_time())
    elif args.cmd == "game":
        game(args.m)
    elif args.cmd == "fib":
        print(fib(args.n))

    elif args.cmd == "reverse":
        print(reverse(args.text))

        


if __name__ == "__main__":
    main()
