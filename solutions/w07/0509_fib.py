"""
题号:509
题目:斐波那契数
难度:Easy
考点:滚动数组
链接:https://leetcode.cn/problems/fibonacci-number/

F(0)=0, F(1)=1, F(n)=F(n-1)+F(n-2)。

Constraints: 0 <= n <= 30。

要求:用滚动数组做到 O(1) 空间,不要用递归(会超时)。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def fib(n: int) -> int:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert fib(2) == 1
    assert fib(3) == 2
    assert fib(4) == 3
    assert fib(0) == 0
    assert fib(1) == 1
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
