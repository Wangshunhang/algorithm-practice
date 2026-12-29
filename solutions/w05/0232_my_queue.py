"""
题号:232
题目:用栈实现队列
难度:Easy
考点:双栈
链接:https://leetcode.cn/problems/implement-queue-using-stacks/

只用两个栈实现队列。

Constraints: 1 <= x <= 9,最多 100 次操作。

关键:push 到 in 栈;pop/peek 时若 out 栈空,把 in 全部倒过去。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


class MyQueue:
    def __init__(self):
        ...  # TODO: 实现

    def push(self, x: int) -> None:
        ...  # TODO: 实现

    def pop(self) -> int:
        ...  # TODO: 实现

    def peek(self) -> int:
        ...  # TODO: 实现

    def empty(self) -> bool:
        ...  # TODO: 实现


# ---------- 边界用例 ----------
if __name__ == "__main__":
    q = MyQueue()
    q.push(1); q.push(2)
    assert q.peek() == 1
    assert q.pop() == 1
    assert q.empty() is False
    q.pop(); assert q.empty() is True
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
