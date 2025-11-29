"""
快速预测脚本 - 使用示例
"""

import os
import sys
from pathlib import Path

# 添加项目路径
sys.path.insert(0, str(Path(__file__).parent))

from AlgoScheduler.predict_future import FuturePrediction


def main():
    """快速预测示例"""
    
    # ==================== 配置参数 ====================
    
    # 1. 模型目录 (必填)
    # 从实验目录中选择一个，例如: "exp_20251117_185232"
    EXPERIMENT_DIR = "D:\\AlgoScheduler\\algo_new\\exp_20251126_002243"  # 修改为您的模型目录
    
    # 2. 预测起始日期 (必填)
    # 从这个日期开始预测未来30天
    SPLIT_DATE = "2025-10-01"  # 修改为您的预测日期
    
    # 3. 酒店ID (可选)
    # 如果数据库有多个酒店，指定酒店ID
    HOTEL_ID = 1  # 或者设置为具体数字，如: 1
    
    # 4. 总房间数 (可选)
    TOTAL_ROOM = 536
    
    # 5. 数据文件绝对路径 (必填)
    DATA_FILE = r"D:\AlgoScheduler\algo_new\AlgoScheduler\data\raw\hotel_data_20250930_194611.xlsx"  # 修改为您的数据文件路径
    
    # ==================================================
    
    print("="*60)
    print("酒店未来30天预测")
    print("="*60)
    print(f"模型目录: {EXPERIMENT_DIR}")
    print(f"预测起始日期: {SPLIT_DATE}")
    print(f"预测天数: T+1 到 T+30")
    print("="*60)
    print()
    
    # 检查模型目录是否存在
    if not Path(EXPERIMENT_DIR).exists():
        print(f"错误: 模型目录不存在: {EXPERIMENT_DIR}")
        print()
        print("可用的实验目录:")
        exp_dirs = [d for d in Path(".").glob("exp_*") if d.is_dir()]
        for exp_dir in sorted(exp_dirs)[-5:]:  # 显示最近5个
            print(f"  - {exp_dir}")
        return
    
    # 设置内存优化环境变量
    os.environ['OMP_NUM_THREADS'] = '2'
    os.environ['MKL_NUM_THREADS'] = '2'
    os.environ['NUMEXPR_NUM_THREADS'] = '2'
    
    try:
        # 创建预测器
        predictor = FuturePrediction(
            experiment_dir=EXPERIMENT_DIR,
            split_date=SPLIT_DATE,
            hotel_id=HOTEL_ID,
            total_room=TOTAL_ROOM
        )
        
        # 执行预测
        output_file = predictor.run(data_file_path=DATA_FILE)
        
        print()
        print("="*60)
        print("预测成功!")
        print(f"结果文件: {output_file}")
        print("="*60)
        
    except Exception as e:
        print()
        print("="*60)
        print(f"预测失败: {e}")
        print("="*60)
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
