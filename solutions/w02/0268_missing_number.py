"""
题号:268
题目:丢失的数字
难度:Easy
考点:数学 / 异或
链接:https://leetcode.cn/problems/missing-number/

nums 包含 [0, n] 中的 n 个数,找出缺失的那个。

Constraints: 1 <= len(nums) <= 10^4。

进阶:O(n) 时间 O(1) 空间。

思路(先写思路再写代码):
    1.等差数列求和，sn= 1/2(n(n+1))

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""


# def missing_number(nums: list[int]) -> int:
#     # 方法1看成一个等差数列首项0，公差d,n+1项
#     n = len(nums)
#     d = 1
#     sn = n*0 +*(n*(n+1)*d)//2
#     sums = sum(x for x in nums)
#     return sn-sums

#     # 方法2 用原地哈希
# def missing_number(nums: list[int]) -> int:
#     n = len(nums)

#     for i in range(n):
#         # 不断把 nums[i] 换到它对应的下标
#         while nums[i] < n and nums[i] != i:
#             target = nums[i]
#             nums[i], nums[target] = nums[target], nums[i]

#     # 第一个位置不对的下标，就是缺失数字
#     for i in range(n):
#         if nums[i] != i:
#             return i

#     # 0 到 n-1 都在，说明缺的是 n
#     return n

    # 方法3 异或 0 ^ n = n,n ^ n = 0
def missing_number(nums: list[int]) -> int:
    res = len(nums)
    for i,x in enumerate(nums) :
        res = res ^ i ^ x
    return res


# ---------- 边界用例 ----------
if __name__ == "__main__":
    assert missing_number([3, 0, 1]) == 2
    assert missing_number([0, 1]) == 2
    assert missing_number([9, 6, 4, 2, 3, 5, 7, 0, 1]) == 8
    assert missing_number([0]) == 1     # 单元素
    # assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
