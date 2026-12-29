"""
题号:27
题目:移除元素
难度:Easy
考点:双指针(原地)
链接:https://leetcode.cn/problems/remove-element/

原地移除所有等于 val 的元素,返回剩余元素个数 k。

Constraints: 0 <= len(nums) <= 100, 0 <= val <= 100。不要使用额外数组。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def remove_element(nums: list[int], val: int) -> int:
    if not nums :
        return 0
    slow = 0
    for fast in range(len(nums)):
        if nums[fast] != val :
            nums[slow] = nums[fast]
            slow += 1
    return slow



# ---------- 边界用例 ----------
if __name__ == "__main__":
    a = [3, 2, 2, 3]
    assert remove_element(a, 3) == 2 and sorted(a[:2]) == [2, 2]
    b = [0, 1, 2, 2, 3, 0, 4, 2]
    assert remove_element(b, 2) == 5 and sorted(b[:5]) == [0, 0, 1, 3, 4]
    c = []
    assert remove_element(c, 1) == 0     # 空输入
    d = [1]
    assert remove_element(d, 1) == 0     # 全部删掉
    # assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")

