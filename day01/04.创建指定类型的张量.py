"""
案例:
    创建指定类型的张量.

涉及到的函数:
    type(torch支持的数据类型)
    half()/double()/float()/short()/int()/long()

你要掌握的函数:
    type()
"""

#导包
import torch

# 场景1 ：创建指定类型的张量

t1 = torch.tensor([1, 2, 3], dtype=torch.float32)  # 创建float32类型的张量
print(f"t1 = {t1}, t1的类型 = {t1.dtype}")
print('-' * 50)

# 场景2 ：创建张量后 做 类型转换
# 思路1 ：type()函数
t2 = t1.type(torch.int32)  # 将t1转换为int32
print(f"t2 = {t2}, t2的类型 = {t2.dtype}")
print('-' * 50)

# 思路2 ：half()/double()/float()/short()/int()/long()函数
print(t2.half())  # 转换为float16
print(t2.double())  # 转换为float64
print(t2.float())  # 转换为float32
print(t2.short())  # 转换为int16
print(t2.int())  # 转换为int32
print(t2.long())  # 转换为int64