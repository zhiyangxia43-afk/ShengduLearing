"""
案例:
    演示如何创建全0, 全1, 指定值的张量.

涉及到的函数如下:
    torch.ones 和 torch.ones_like 创建全1张量
    torch.zeros 和 torch.zeros_like 创建全0张量
    torch.full 和 torch.full_like 创建全为指定值张量

需要你掌握的函数:
    zeros(), full()
"""

#导包
import torch

# 场景1 :torch.ones 和 torch.ones_like 创建全1张量
t1 = torch.ones(2, 3) #创建2行3列的全1张量
print(f"t1 = {t1}, t1的类型 = {type(t1)}")
print('-' * 50)

t2 = torch.tensor([[1, 2, 3], [4, 5, 6]])
t3 = torch.ones_like(t2) #创建和t2形状相同的全1张量
print(f"t3 = {t3}, t3的类型 = {type(t3)}")
print('*' * 50)


# 场景2 :torch.zeros 和 torch.zeros_like 创建全0张量
t1 = torch.zeros(2, 3) #创建2行3列的全0张量
print(f"t1 = {t1}, t1的类型 = {type(t1)}")
print('-' * 50)

t2 = torch.tensor([[1, 2, 3], [4, 5, 6]])
t3 = torch.zeros_like(t2) #创建和t2形状相同的全0张量
print(f"t3 = {t3}, t3的类型 = {type(t3)}")
print('*' * 50)

# 场景3 :torch.full 和 torch.full_like 创建全为指定值张量
t1 = torch.full((2, 3), 5) #创建2行3列的全为5的张量
print(f"t1 = {t1}, t1的类型 = {type(t1)}")
print('-' * 50)

t2 = torch.tensor([[1, 2, 3], [4, 5, 6]])
t3 = torch.full_like(t2, 5) #创建和t2形状相同的全为5的张量
print(f"t3 = {t3}, t3的类型 = {type(t3)}")
print('*' * 50)
