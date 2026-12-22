
'''
张量的基本创建方式
张量(Tensor):PyTorch框架属于最常用的深度学习框架,无论(ANN,CNN,RNN),底层在处理数据时，都是用张量来处理
张量的基本创建方式:
    torch.tensor 根据指定数据创建张量
    torch.Tensor 根据形状创建张量，其也可用来创建指定数据的张量
    torch.IntTensor  torch.FloatTensor  torch.DoubleTensor  torch.LongTensor  torch.ShortTensor  torch.ByteTensor  torch.BoolTensor 根据创建指定类型的张量
'''


#导包
import torch
import numpy as np

#1. 定义函数 演示torch.tensor 根据指定数据创建张量
def dm01():
    # 场景1 : 标量 张量
    t1 = torch.tensor(10)
    print(f"t1 = {t1}, t1的类型 = {type(t1)}")
    print('-' * 50)

    # 场景2 : 二维列表 到 张量
    t2 = torch.tensor([[1, 2, 3], [4, 5, 6]])
    print(f"t2 = {t2}, t2的类型 = {type(t2)}")
    print('-' * 50)

    # 场景3 : numpy nd数组到 张量
    data = np.random.randint(1, 10, size=(2, 3))
    t3 = torch.tensor(data)
    print(f"t3 = {t3}, t3的类型 = {type(t3)}")
    print('-' * 50)

    # 场景4 : 尝试直接创建  指定维度(例如: 2行3列)的张量,但是没有指定数据,会报错
    # t4 = torch.tensor(2, 3)  # 报错

   
#2. 定义函数 演示torch.Tensor 根据形状创建张量，其也可用来创建指定数据的张量
def dm02():
    # 场景1 : 标量 张量
    t1 = torch.Tensor(10)
    print(f"t1 = {t1}, t1的类型 = {type(t1)}")
    print('-' * 50)

    # 场景2 : 二维列表 到 张量
    t2 = torch.Tensor([[1, 2, 3], [4, 5, 6]])
    print(f"t2 = {t2}, t2的类型 = {type(t2)}")
    print('-' * 50)

    # 场景3 : numpy nd数组到 张量
    data = np.random.randint(1, 10, size=(2, 3))
    t3 = torch.Tensor(data)
    print(f"t3 = {t3}, t3的类型 = {type(t3)}")
    print('-' * 50)

    # 场景4 : 尝试直接创建  指定维度(例如: 2行3列)的张量
    t4 = torch.Tensor(2, 3)  
    print(f"t4 = {t4}, t4的类型 = {type(t4)}")
    print('-' * 50)

#3. 定义函数 演示torch.IntTensor  torch.FloatTensor  torch.DoubleTensor  torch.LongTensor  torch.ShortTensor  torch.ByteTensor  torch.BoolTensor 根据创建指定类型的张量
def dm03():
    # 场景1 : 标量 张量
    t1 = torch.IntTensor(10)
    print(f"t1 = {t1}, t1的类型 = {type(t1)}")
    print('-' * 50)

    # 场景2 : 二维列表 到 张量
    data = [[1, 2, 3], [4, 5, 6]]
    t2 = torch.FloatTensor(data)
    print(f"t2 = {t2}, t2的类型 = {type(t2)}")
    print('-' * 50)

    # 场景3 : numpy nd数组到 张量
    data = np.random.randint(1, 10, size=(2, 3))
    t3 = torch.IntTensor(data)
    print(f"t3 = {t3}, t3的类型 = {type(t3)}")
    print('-' * 50)

    # 场景4 : 如果类型不匹配 会尝试自动转换类型
    data = np.random.randint(1, 10, size=(2, 3))
    t3 = torch.FloatTensor(data)
    print(f"t3 = {t3}, t3的类型 = {type(t3)}")
    print('-' * 50)
if __name__ == "__main__":
    #dm01()
    #dm02()
    dm03()
