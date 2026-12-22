"""
案例:
    演示张量常用的运算函数.
涉及到的 API(函数) 如下:
    sum(), max(), min(), mean()                     -> 都有 dim 参数, 0表示列, 1表示行
    pow(), sqrt(), exp(), log(), log2(), log10()    -> 没有dim参数
掌握的函数:
    sum(), max(), min(), mean()
"""
# 导包
import torch

# 1. 定义张量 记录初值
t1 = torch.tensor([[1, 2, 3], [4, 5, 6]], dtype=torch.float)

print("t1 = ", t1)



# 2. 演示有dim参数的函数
# 2.1 求和 sum()

print(t1.sum(dim = 0))  # 求所有列的和
print(t1.sum(dim = 1))  # 求所有行的和
print(t1.sum())        # 求所有元素的和
print("=====================================")

# 2.2 求最大值 max()
print(t1.max(dim = 0))  # 求所有列的最大值
print(t1.max(dim = 1))  # 求所有行的最大值
print(t1.max())        # 求所有元素的最大值
print("=====================================")

# mean() 求平均值
print(t1.mean(dim = 0))  # 求所有列的平均值
print(t1.mean(dim = 1))  # 求所有行的平均值
print(t1.mean())        # 求所有元素的平均值
print("=====================================")

# 3.演示没有dim参数的函数
#pow() 求幂
print(t1.pow(2))  # 求平方
print(t1.pow(3))  # 求立方
print(t1 ** 3)  #效果同上
print("=====================================")

#sqrt() 求平方根
print(t1.sqrt())  # 求平方根
print("=====================================")

#exp() 求指数 e的n次幂, n是张量中的元素
print(t1.exp())  # 求指数
print("=====================================")

#log() 求自然对数
print(t1.log())  # 求自然对数
print(t1.log2())  # 求以2为底的对数
print(t1.log10())  # 求以10为底的对数


