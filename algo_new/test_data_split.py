"""测试三分数据集功能"""
import sys
sys.path.append('d:/AlgoScheduler/algo_new/AlgoScheduler')

from algorithm_otb import load_data, setup_experiment_dir
import pandas as pd

# 创建日志记录器
experiment_id, experiment_dir, logger = setup_experiment_dir()

# 数据文件路径
train_file = r'D:\AlgoScheduler\algo_new\AlgoScheduler\data\raw\hotel_data_20251121_172433.xlsx'

print("\n" + "="*60)
print("测试三分数据集功能")
print("="*60)

# 测试加载训练集
print("\n[1] 加载训练集:")
train_df = load_data(logger, file_name=train_file, data_type='train')
if train_df is not None:
    print(f"✓ 训练集加载成功: {len(train_df)} 行")
    print(f"  时间范围: {train_df['captureDate'].min()} 到 {train_df['captureDate'].max()}")

# 测试加载验证集
print("\n[2] 加载验证集:")
validation_df = load_data(logger, file_name=train_file, data_type='validation')
if validation_df is not None:
    print(f"✓ 验证集加载成功: {len(validation_df)} 行")
    print(f"  时间范围: {validation_df['captureDate'].min()} 到 {validation_df['captureDate'].max()}")
    val_days = (validation_df['captureDate'].max() - validation_df['captureDate'].min()).days + 1
    print(f"  实际天数: {val_days} 天")

# 测试加载测试集
print("\n[3] 加载测试集:")
test_df = load_data(logger, file_name=train_file, data_type='test')
if test_df is not None:
    print(f"✓ 测试集加载成功: {len(test_df)} 行")
    print(f"  时间范围: {test_df['captureDate'].min()} 到 {test_df['captureDate'].max()}")
    test_days = (test_df['captureDate'].max() - test_df['captureDate'].min()).days + 1
    print(f"  实际天数: {test_days} 天")

# 验证数据集之间没有重叠
print("\n[4] 验证数据集时间范围:")
if train_df is not None and validation_df is not None and test_df is not None:
    train_max = train_df['captureDate'].max()
    val_min = validation_df['captureDate'].min()
    val_max = validation_df['captureDate'].max()
    test_min = test_df['captureDate'].min()
    
    print(f"  训练集最大日期: {train_max}")
    print(f"  验证集范围: {val_min} 到 {val_max}")
    print(f"  测试集最小日期: {test_min}")
    
    if train_max < val_min and val_max < test_min:
        print("  ✓ 数据集时间范围正确，没有重叠")
    else:
        print("  ✗ 警告：数据集时间范围有重叠！")

print("\n" + "="*60)
print("测试完成")
print("="*60)
