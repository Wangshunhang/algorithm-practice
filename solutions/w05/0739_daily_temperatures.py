"""
题号:739
题目:每日温度
难度:Medium
考点:单调栈(模板)
链接:https://leetcode.cn/problems/daily-temperatures/

对每个位置,返回后面第一个更暖温度的距离,没有则 0。

Constraints: 1 <= len(temperatures) <= 10^5。

这是单调栈模板题,务必默写。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def daily_temperatures(temperatures: list[int]) -> list[int]:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert daily_temperatures([73,74,75,71,69,72,76,73]) == [1,1,4,2,1,1,0,0]
    assert daily_temperatures([30,40,50,60]) == [1,1,1,0]
    assert daily_temperatures([30,60,90]) == [1,1,0]
    assert daily_temperatures([90,80,70]) == [0,0,0]   # 递减
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
