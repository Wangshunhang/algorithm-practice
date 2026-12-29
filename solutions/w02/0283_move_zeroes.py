"""
题号:283
题目:移动零
难度:Easy
考点:双指针
链接:https://leetcode.cn/problems/move-zeroes/

把所有 0 移到末尾,保持非零元素的相对顺序。原地修改。

Constraints: 1 <= len(nums) <= 10^4。

思路(先写思路再写代码):
    1.

边界用例(写进下面 __main__,至少 3 个):
    - 空输入 / 最小输入
    - 重复元素
    - 边界值(0、负数、最大值)
    - 数据范围:见上方 Constraints
"""

# #方法一 ：不优雅O(n²),循环套循环
# def move_zeroes(nums: list[int]) -> None:
#     for slow in range(len(nums)) :
#         if nums[slow] == 0 : #从左往右先找0，找到0了再往后遍历一个非0值再交换值
#             for fast in range(slow+1,len(nums)) :
#                 if nums[fast] != 0 :
#                     nums[slow],nums[fast] = nums[fast],nums[slow] #把非0值和第一个0交换，然后开始下个循环
#                     break #一定要记得交换一次值后这个循环要跳出
#     return nums

#方法二 ：标准快慢指针
def move_zeroes(nums):
    slow = 0  # slow 指向下一个非零元素应该放的位置，用fast找非0元素
    for fast in range(len(nums)):
        if nums[fast] != 0:
            nums[slow], nums[fast] = nums[fast], nums[slow]
            slow += 1
    # return nums

#方法三 ：直接赋值，然后补0
def move_zeroes(nums: list[int]) -> None:
    slow = 0
    for fast in range(len(nums)):
        if nums[fast] != 0:
            nums[slow] = nums[fast]
            slow += 1
    for i in range(slow, len(nums)):
        nums[i] = 0

# ---------- 边界用例 ----------
if __name__ == "__main__":
    a = [0, 1, 0, 3, 12]; move_zeroes(a)
    assert a == [1, 3, 12, 0, 0]
    b = [0]; move_zeroes(b)
    assert b == [0]                       # 单元素全0
    c = [1, 2]; move_zeroes(c)
    assert c == [1, 2]                    # 没有0
    d = [0, 0, 1]; move_zeroes(d)
    assert d == [1, 0, 0]
    # assert False, "TODO: 还没写实现 —— 写完后这条会自动消失时才删掉它"
    print("通过")
