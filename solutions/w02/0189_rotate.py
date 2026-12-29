"""
题号:189
题目:轮转数组
难度:Medium
考点:数组反转技巧
链接:https://leetcode.cn/problems/rotate-array/

将数组向右轮转 k 步。原地修改。

Constraints: 1 <= len(nums) <= 10^5, 0 <= k <= 10^5。

技巧:k 可能大于 len(nums),记得先取模;三次反转法可做到 O(1) 空间。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""

# def rotate(nums: list[int], k: int) -> None:
#     k = k % len(nums)
#     if k == 0 :
#         return nums
#     # 先按照正常思路,数据量小的时候可以，对，就是 超时（超出时间限制），不是逻辑错。
#     # 原因：
#     # nums.pop() 取最后一个：快
#     # nums.insert(0, last) 插到最前面：Python 要把数组里所有元素往后挪一格
#     # 数组很长、轮转次数又多时，就反复全量搬数据 → O (k × n)，大数据直接超时
#     while k > 0 :
#         last = nums.pop()
#         nums.insert(0, last)
#         k -=1
#     return nums

def rotate(nums: list[int], k: int) -> None:
    n = len(nums)        # 数组长度
    k %= n               # 去掉多转的整圈

    def reverse(l, r):   # 反转 nums[l:r+1]
        while l < r:     # 左右没相遇
            nums[l], nums[r] = nums[r], nums[l]  # 交换
            l += 1       # 左指针右移
            r -= 1       # 右指针左移

    reverse(0, n - 1)    # 全部反转
    reverse(0, k - 1)     # 前 k 个反转
    reverse(k, n - 1)    # 后面反转
    return nums

# 切片也可以完成，但本质上新建了个新数组不是修改原数组
# nums[:] = nums[-k:] + nums[:-k]
# ---------- 边界用例 ----------
if __name__ == "__main__":
    a = [1, 2, 3, 4, 5, 6, 7]; rotate(a, 3)
    assert a == [5, 6, 7, 1, 2, 3, 4]
    b = [-1, -100, 3, 99]; rotate(b, 2)
    assert b == [3, 99, -1, -100]
    c = [1]; rotate(c, 5)
    assert c == [1]                       # k > len
    d = [1, 2]; rotate(d, 0)
    assert d == [1, 2]                    # k=0
    # assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")                                    
