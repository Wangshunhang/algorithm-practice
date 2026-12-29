"""
题号:66
题目:加一
难度:Easy
考点:数组模拟
链接:https://leetcode.cn/problems/plus-one/

非负整数用数字数组表示,加一后返回新数组。

Constraints: 1 <= len(digits) <= 100, digits[i] ∈ [0,9],最高位不含前导0(除0本身)。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""

# # 1、这里直接修改原数组了，虽然可以解题，但不符合题意，可以新建个aaa = digits.copy()的但没必要，但其实原题没有要求不能改原数组，所以这个解法也可以
# def plus_one(digits: list[int]) -> list[int]:
#     if not digits :
#         return []
#     for i in range(len(digits)-1,-1,-1) :
#         if digits[i] + 1 < 10 :
#             digits[i] = digits[i] + 1
#             return digits
#         else :
#             digits[i] = 0
#     return [1]+digits


def plus_one(digits: list[int]) -> list[int]:
    n = len(digits)
    for i in range(n - 1, -1, -1):
        if digits[i] != 9:
            digits[i] += 1
            for j in range(i + 1, n):
                digits[j] = 0
            return digits

    # digits 中所有的元素均为 9
    return [1] + [0] * n
# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert plus_one([1, 2, 3]) == [1, 2, 4]
    assert plus_one([4, 3, 2, 1]) == [4, 3, 2, 2] 
    assert plus_one([9]) == [1, 0]                  # 单元素进位
    assert plus_one([9, 9, 9]) == [1, 0, 0, 0]      # 全9进位
    assert plus_one([0]) == [1]
    # assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
