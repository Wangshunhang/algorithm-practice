"""
题号:155
题目:最小栈
难度:Medium
考点:辅助栈
链接:https://leetcode.cn/problems/min-stack/

设计栈,支持 O(1) 获取栈中最小值。

Constraints: 最多 3*10^4 次操作。

技巧:辅助栈同时记录「到当前为止的最小值」。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


class MinStack:
    def __init__(self):
        ...  # TODO: 实现

    def push(self, val: int) -> None:
        ...  # TODO: 实现

    def pop(self) -> None:
        ...  # TODO: 实现

    def top(self) -> int:
        ...  # TODO: 实现

    def get_min(self) -> int:
        ...  # TODO: 实现


# ---------- 边界用例 ----------
if __name__ == "__main__":
    s = MinStack()
    s.push(-2); s.push(0); s.push(-3)
    assert s.get_min() == -3
    s.pop()
    assert s.top() == 0
    assert s.get_min() == -2
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
