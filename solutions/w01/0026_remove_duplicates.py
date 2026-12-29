"""
题号:26
题目:删除有序数组中的重复项
难度:Easy
考点:双指针(原地)
链接:https://leetcode.cn/problems/remove-duplicates-from-sorted-array/

数组已按非递减排序,原地去重,返回去重后的长度 k(num中前k个元素应为去重结果)。

Constraints: 1 <= len(nums) <= 3*10^4, 已排序。不要使用额外数组。

注意:返回值是长度,LeetCode 会自动检查前 k 个元素。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


def remove_duplicates(nums: list[int]) -> int:
    if not nums:
        return 0
    slow = 0
    for fast in range(1, len(nums)):
        if nums[fast] != nums[slow]:
            slow += 1
            nums[slow] = nums[fast]
    return slow + 1

    # 2：
    # aaa = []
    # for  m in range(len(nums)) :
    #     if nums[m] not in aaa :
    #         aaa.append(nums[m])
    # nums = aaa    
    # return len(nums)

# ---------- 边界用例 ----------
if __name__ == "__main__":
    a = [1, 1, 2]
    assert remove_duplicates(a) == 2 and a[:2] == [1, 2]
    b = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    assert remove_duplicates(b) == 5 and b[:5] == [0, 1, 2, 3, 4]
    c = [1]
    assert remove_duplicates(c) == 1   # 单元素
    d = [1, 1, 1]
    assert remove_duplicates(d) == 1   # 全重复
    # assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
