'''
创建线性和随机张量
涉及到的函数:
    torch.arange()  创建线性张量
    torch.linspace()  创建线性张量
    torch.random.initial_seed()  设置随机种子
    torch.random.manual_seed()  设置随机种子
    torch.rand()  创建随机浮点型张量 torch.randn() 创建标准正态分布随机张量

掌握函数：
    arange()  创建线性张量
    linspace()  创建线性张量
    manual_seed()  设置随机种子
    randint()  创建随机整数张量

'''

#导包
import torch

#1. 定义函数，演示创建线性张量
def dm01():
    # 场景1 : 创建线性张量
    #参1: 起始值 参2: 终止值 参3: 步长
    t1 = torch.arange(0, 10, 2)  # [0, 2, 4, 6, 8]
    print(f"t1 = {t1}, t1的类型 = {type(t1)}")
    print('-' * 50)

    # 场景2 : 创建线性张量
    #参1: 起始值参2: 终止值 参3: 元素的个数
    t2 = torch.linspace(1, 10, 4)  #[1.0000, 4.0000, 7.0000, 10.0000]
    print(f"t2 = {t2}, t2的类型 = {type(t2)}")
    print('-' * 50)

#2. 定义函数，演示创建随机张量
def dm02():
    #step:设计随机种子
    #torch.initial_seed() #默认采用系统时间作为随机种子,每次生成的随机数都不一样
    torch.manual_seed(3)  # 设置随机种子,保证每次生成的随机数相同
    # 场景1 : 创建随机浮点型张量
    t1 = torch.rand(2, 3)  # 创建2行3列的随机浮点型张量
    print(f"t1 = {t1}, t1的类型 = {type(t1)}")
    print('-' * 50)

    # 场景2 : 创建标准正态分布随机张量
    t2 = torch.randn(2, 3)  # 创建2行3列的标准正态分布随机张量
    print(f"t2 = {t2}, t2的类型 = {type(t2)}")
    print('-' * 50)

    # 场景3 : 创建随机整数张量
    t3 = torch.randint(1, 10, (2, 3))  # 创建2行3列的随机整数张量
    print(f"t3 = {t3}, t3的类型 = {type(t3)}")
    print('-' * 50)

if __name__ == "__main__":
    #dm01()
    dm02()