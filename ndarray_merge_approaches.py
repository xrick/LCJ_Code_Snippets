import numpy as np

'''
approach 1: 使用np.concatenate

# 垂直堆疊 (結果形狀為 (2,n))
result_v = np.concatenate([array1, array2], axis=0)

# 水平堆疊 (結果形狀為 (1,2n))
result_h = np.concatenate([array1, array2], axis=1)


approach 2: 使用np.vstack and np.hstack

# 垂直堆疊 (2,n)
result_v = np.vstack((array1, array2))

# 水平堆疊 (1,2n)
result_h = np.hstack((array1, array2))

'''
###範例

# 創建示例數組
array1 = np.array([[1, 2, 3]])  # 形狀 (1,3)
array2 = np.array([[4, 5, 6]])  # 形狀 (1,3)

# 垂直堆疊
v_stack = np.vstack((array1, array2))
# 結果: [[1, 2, 3],
#        [4, 5, 6]]  # 形狀 (2,3)

# 水平堆疊
h_stack = np.hstack((array1, array2))
# 結果: [[1, 2, 3, 4, 5, 6]]  # 形狀 (1,6)

##建議
# 如果想要保持一行但合併列，使用 hstack 或 concatenate(axis=1)
# 如果想要將兩行堆疊，使用 vstack 或 concatenate(axis=0)