# 内存优化版运行脚本
# 解决 DLL load failed 错误

import os
import gc
import sys

# 设置环境变量优化
os.environ['OMP_NUM_THREADS'] = '2'
os.environ['MKL_NUM_THREADS'] = '2'
os.environ['NUMEXPR_NUM_THREADS'] = '2'
os.environ['OPENBLAS_NUM_THREADS'] = '2'
os.environ['VECLIB_MAXIMUM_THREADS'] = '2'
os.environ['PYTORCH_CUDA_ALLOC_CONF'] = 'max_split_size_mb:128'

print("=" * 50)
print("内存优化已启用")
print("=" * 50)

# 强制垃圾回收
gc.collect()

# 导入torch前设置
import torch
torch.set_num_threads(2)

# 检查内存
try:
    import psutil
    mem = psutil.virtual_memory()
    print(f"当前内存使用: {mem.percent}%")
    print(f"可用内存: {mem.available / 1024**3:.2f}GB")
    
    if mem.percent > 80:
        print("\n警告: 内存使用率过高!")
        print("建议:")
        print("1. 关闭不必要的应用程序")
        print("2. 增加虚拟内存(页面文件)")
        print("=" * 50)
except:
    pass

# 运行主程序
if __name__ == "__main__":
    # 添加项目路径
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    
    # 导入并运行
    from AlgoScheduler import algorithm_otb
    
    print("\n开始运行程序...")
    print("=" * 50)
    
    # 根据需要修改参数
    algorithm_otb.main(
        type='rl_prediction',  # 或其他类型
        train_file='train.xlsx',
        split_date='2025-03-01'
    )
