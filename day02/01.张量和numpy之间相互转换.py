"""
案例:
    演示张量 和 numpy之间如何相互转换, 以及 如何从标量张量中 提取其内容.

涉及到的API:
    场景1: 张量 -> numpy  nd数组对象
        张量对象.numpy()            共享内存
        张量对象.numpy().copy()     不共享内存,  链式编程写法.
    场景2: numpy nd数组 -> 张量.
        from_numpy()              共享内存
        torch.tensor(nd数组)       不共享内存
    场景3: 从标量张量中 提取其内容.
        标量张量.item()

掌握:
    张量 -> numpy:   张量对象.numpy()
    numpy -> 张量:   torch.tensor(nd数组)
    从标量张量中 提取其内容:  标量张量.item()
"""

import torch
import numpy as np

# 1. 定义函数，演示：张量 -> numpy  nd数组对象
def dem01():
    # 1.创建张量
    t1 = torch.tensor([1, 2, 3])
    print(f't1: {t1}, type: {type(t1)}')

    # 2.张量 -> numpy  nd数组对象
    #n1 = t1.numpy()  # 共享内存
    n1 = t1.numpy().copy()  # 不共享内存,  链式编程写法.
    print(f'n1: {n1}, type: {type(n1)}')

    # 3.演示上述方式。是否共享内存
    t1[0] = 100
    print(f't1: {t1}, type: {type(t1)}')
    print(f'n1: {n1}, type: {type(n1)}')  # 不共享内存,  链式编程写法.

#  2. 定义函数，演示：numpy nd数组 -> 张量
def dem02():
    # 1.创建numpy nd数组

    n2 = np.array([1, 2, 3])
    print(f'n2: {n2}, type: {type(n2)}')

    # 2.numpy nd数组 -> 张量
    #t2 = torch.from_numpy(n2)  # 共享内存
    t2 = torch.tensor(n2)  # 不共享内存
    print(f't2: {t2}, type: {type(t2)}')

    # 3.演示上述方式。是否共享内存
    n2[0] = 100
    print(f'n2: {n2}, type: {type(n2)}')
    print(f't2: {t2}, type: {type(t2)}')  # 不共享内存


# 3. 定义函数，演示：从标量张量中 提取其内容.
def dem03():
    # 1.创建标量张量
    t3 = torch.tensor(100)  #可以
    #t3 = torch.tensor([100,])  #也可以
    #t3 = torch.tensor([100, 200])  #不可以, 不是标量张量
    print(f't3: {t3}, type: {type(t3)}')

    # 2.从标量张量中 提取其内容.
    n3 = t3.item()
    print(f'n3: {n3}, type: {type(n3)}')



if  __name__ == '__main__':
    #dem01()
    #dem02()
    dem03()