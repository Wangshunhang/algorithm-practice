"""
题号:125
题目:验证回文串
难度:Easy
考点:对撞双指针
链接:https://leetcode.cn/problems/valid-palindrome/

只考虑字母和数字字符,忽略大小写,判断是否回文。

Constraints: 1 <= len(s) <= 2*10^5,含空格和标点。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def is_palindrome(s: str) -> bool:
    # TODO: 实现
    pass


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert is_palindrome('A man, a plan, a canal: Panama') is True
    assert is_palindrome('race a car') is False
    assert is_palindrome(' ') is True          # 只有空白(无字符视为回文)
    assert is_palindrome('0P') is False
    assert is_palindrome('.,') is True          # 只有标点
    assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
