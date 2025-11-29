"""
测试 expInitial capture_date 修复效果

验证：当 capture_date 距离 split_date 超过两周时，是否仍能正确拟合
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import sys
sys.path.append('AlgoScheduler')
from algorithm_otb硬截断残差 import expInitial

# 加载数据
data = pd.read_excel('AlgoScheduler/data/raw/hotel_data_20251011_193000.xlsx')

print("="*80)
print("测试 expInitial 修复效果 - capture_date 传参")
print("="*80)

# 测试参数
hotel_id = 1
split_date = '2025-10-11'  # occupancyDate
T_values = [1, 2, 3]  # T+1, T+2, T+3

# 测试不同的 capture_date
test_dates = [
    ('2025-09-27', '2周前'),  # split_date - 14天
    ('2025-10-04', '1周前'),  # split_date - 7天
    ('2025-10-10', '1天前'),  # split_date - 1天
    ('2025-10-25', '2周后'),  # split_date + 14天 ⚠️ 关键测试
    ('2025-11-01', '3周后'),  # split_date + 21天 ⚠️ 关键测试
]

print(f"\n📋 测试配置:")
print(f"  - Hotel ID: {hotel_id}")
print(f"  - Split Date (occupancyDate): {split_date}")
print(f"  - 预测范围: T+1, T+2, T+3")
print(f"  - 测试 capture_date: {len(test_dates)} 个时间点")

for T in T_values:
    print(f"\n{'='*80}")
    print(f"测试 T+{T} 预测")
    print(f"{'='*80}")
    
    results = []
    
    for capture_date, desc in test_dates:
        # 旧方法：不传 capture_date（会失败）
        try:
            exp_old = expInitial(data=data, hotel_id=hotel_id, T=T, split_date=split_date)
            pred_old = exp_old.pred()  # 旧逻辑
            pred_old_val = pred_old if pred_old is not None else None
        except Exception as e:
            pred_old_val = None
        
        # 新方法：传入 capture_date
        try:
            exp_new = expInitial(data=data, hotel_id=hotel_id, T=T, split_date=split_date)
            pred_new = exp_new.pred(capture_date=capture_date)  # 新逻辑
            pred_new_val = pred_new if pred_new is not None else None
        except Exception as e:
            pred_new_val = None
        
        # 获取真实值
        try:
            real_data = data[(data['hotel_id'] == hotel_id) & 
                           (data['occupancyDate'] == split_date) & 
                           (data['captureDate'] == capture_date)]
            real_val = real_data['roomsSold'].values[0] if len(real_data) > 0 else None
        except:
            real_val = None
        
        results.append({
            'capture_date': capture_date,
            'desc': desc,
            'pred_old': pred_old_val,
            'pred_new': pred_new_val,
            'real': real_val
        })
    
    # 显示结果
    print(f"\n{'Capture Date':<15} {'描述':<10} {'旧方法预测':<15} {'新方法预测':<15} {'真实值':<15} {'状态'}")
    print("-" * 85)
    
    for r in results:
        old_str = f"{r['pred_old']:.2f}" if r['pred_old'] is not None else "None"
        new_str = f"{r['pred_new']:.2f}" if r['pred_new'] is not None else "None"
        real_str = f"{r['real']:.2f}" if r['real'] is not None else "N/A"
        
        # 判断状态
        if r['pred_new'] is not None:
            if r['real'] is not None:
                error = abs(r['pred_new'] - r['real'])
                status = f"✅ MAE={error:.2f}" if error < 50 else f"⚠️ MAE={error:.2f}"
            else:
                status = "✅ 已生成"
        else:
            status = "❌ 失败"
        
        print(f"{r['capture_date']:<15} {r['desc']:<10} {old_str:<15} {new_str:<15} {real_str:<15} {status}")

print(f"\n{'='*80}")
print("总结")
print(f"{'='*80}")
print("""
✅ 修复内容：
   1. expInitial.pred() 添加 capture_date 参数
   2. 使用 capture_date 之前 30 天的历史数据进行拟合
   3. 修复了所有调用点（训练、验证、RL推理）

🎯 预期效果：
   - capture_date 在 split_date 之后（如 +14天、+21天）时，能正确拟合
   - 不再受限于 "captureDate <= split_date - T" 的错误逻辑
   - 预测准确性在各个时间点保持稳定

⚠️ 关键测试：
   - "2周后" 和 "3周后" 的预测应该成功且准确
   - 如果仍然失败，说明数据中缺少对应的历史记录
""")
