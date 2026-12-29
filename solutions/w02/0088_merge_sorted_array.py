"""
题号:88
题目:合并两个有序数组
难度:Easy
考点:双指针(从后往前)
链接:https://leetcode.cn/problems/merge-sorted-array/

nums1 有 m+n 个位置,前 m 个有效;把 nums2 合并进 nums1 并保持有序。原地修改 nums1。

Constraints: 0 <= m, n <= 200。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""

# # 1\直接拼接上去再sort，本笔方法，不聪明，但是可以过
# def merge(nums1: list[int], m: int, nums2: list[int], n: int) -> None:
#     for i in range(m+n-1,m+n-1-n,-1) :
#         nums1[i] = nums2[i-n]
#     return nums1.sort()

# #  2、更暴力
# def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
#     nums1[m:] = nums2
#     nums1.sort()

# 3、双指针 这种还是用while吧，不一样长,这是聪明办法
def merge(nums1: List[int], m: int, nums2: List[int], n: int) -> None:
    a = m - 1
    b = n - 1
    c = m + n -1
    while b >= 0:
        if a >= 0 and nums1[a] >= nums2[b]:
            nums1[c] = nums1[a]
            a -= 1
        else:
            nums1[c] = nums2[b]
            b -= 1
        c -= 1



# ---------- 边界用例 ----------
if __name__ == "__main__":
    a = [1, 2, 3, 0, 0, 0]; merge(a, 3, [2, 5, 6], 3)
    assert a == [1, 2, 2, 3, 5, 6]
    b = [1]; merge(b, 1, [], 0)
    assert b == [1]                       # n=0
    c = [0]; merge(c, 0, [1], 1)
    assert c == [1]                       # m=0
    # assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
