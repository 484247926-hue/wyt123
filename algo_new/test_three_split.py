"""
测试三分割数据集功能
验证训练集、测试集、验证集的正确分割
"""
import sys
import os

# 添加正确的路径
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)
os.chdir(current_dir)

from AlgoScheduler.algorithm_otbsd import load_data
import logging

# 创建简单的logger
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# 测试参数
train_file = r'D:\AlgoScheduler\algo_new\AlgoScheduler\data\raw\hotel_data_20251121_172433.xlsx'
split_date = '2025-10-01'
validation_days = 60

print("="*70)
print("测试三分割数据集功能")
print("="*70)
print(f"数据文件: {train_file}")
print(f"分割日期: {split_date}")
print(f"验证集长度: {validation_days} 天")
print("="*70)

# 测试加载全部数据
print("\n1. 测试加载全部数据 (data_type='all')")
print("-"*70)
df_all = load_data(logger, file_name=train_file, split_date=split_date, 
                   data_type='all', validation_days=validation_days)
if df_all is not None:
    print(f"✓ 成功加载全部数据: {len(df_all)} 行")
    print(f"  时间范围: {df_all['captureDate'].min()} 到 {df_all['captureDate'].max()}")
else:
    print("✗ 加载失败")

# 测试加载训练集
print("\n2. 测试加载训练集 (data_type='train')")
print("-"*70)
df_train = load_data(logger, file_name=train_file, split_date=split_date, 
                     data_type='train', validation_days=validation_days)
if df_train is not None:
    print(f"✓ 成功加载训练集: {len(df_train)} 行")
    print(f"  时间范围: {df_train['captureDate'].min()} 到 {df_train['captureDate'].max()}")
else:
    print("✗ 加载失败")

# 测试加载测试集
print("\n3. 测试加载测试集 (data_type='test')")
print("-"*70)
df_test = load_data(logger, file_name=train_file, split_date=split_date, 
                    data_type='test', validation_days=validation_days)
if df_test is not None:
    print(f"✓ 成功加载测试集: {len(df_test)} 行")
    print(f"  时间范围: {df_test['captureDate'].min()} 到 {df_test['captureDate'].max()}")
    print(f"  实际天数: {(df_test['captureDate'].max() - df_test['captureDate'].min()).days + 1} 天")
else:
    print("✗ 加载失败")

# 测试加载验证集
print("\n4. 测试加载验证集 (data_type='validation')")
print("-"*70)
df_val = load_data(logger, file_name=train_file, split_date=split_date, 
                   data_type='validation', validation_days=validation_days)
if df_val is not None:
    print(f"✓ 成功加载验证集: {len(df_val)} 行")
    print(f"  时间范围: {df_val['captureDate'].min()} 到 {df_val['captureDate'].max()}")
    actual_days = (df_val['captureDate'].max() - df_val['captureDate'].min()).days + 1
    print(f"  实际覆盖天数: {actual_days} 天")
    print(f"  预期覆盖天数: {validation_days} 天")
    if actual_days >= validation_days - 1:  # 允许1天的误差
        print(f"  ✓ 验证集天数符合预期")
    else:
        print(f"  ✗ 警告: 验证集天数不足")
else:
    print("✗ 加载失败")

# 验证数据集不重叠
print("\n5. 验证数据集不重叠")
print("-"*70)
if df_train is not None and df_test is not None and df_val is not None:
    train_max = df_train['captureDate'].max()
    test_min = df_test['captureDate'].min()
    test_max = df_test['captureDate'].max()
    val_min = df_val['captureDate'].min()
    
    print(f"训练集最大日期: {train_max}")
    print(f"测试集日期范围: {test_min} 到 {test_max}")
    print(f"验证集最小日期: {val_min}")
    
    if train_max < test_min:
        print("✓ 训练集和测试集无重叠")
    else:
        print("✗ 警告: 训练集和测试集有重叠")
    
    if test_max <= val_min:
        print("✓ 测试集和验证集无重叠")
    else:
        print("✗ 警告: 测试集和验证集有重叠")
    
    total_count = len(df_train) + len(df_test) + len(df_val)
    if total_count == len(df_all):
        print(f"✓ 数据完整性检查通过: {total_count} == {len(df_all)}")
    else:
        print(f"✗ 警告: 数据总数不匹配 ({total_count} vs {len(df_all)})")

print("\n" + "="*70)
print("测试完成!")
print("="*70)
