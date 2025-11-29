"""
快速配置脚本：测试已保存的模型
"""

import sys
sys.path.insert(0, 'D:\\AlgoScheduler\\algo_new\\AlgoScheduler')

from test_saved_model import SavedModelTester

# ============= 配置参数 =============
EXPERIMENT_DIR = "D:\\AlgoScheduler\\algo_new\\exp_20251126_002243"
DATA_FILE = "D:\\AlgoScheduler\\algo_new\\AlgoScheduler\\data\\raw\\hotel_data_20251121_172433.xlsx"
SPLIT_DATE = "2025-10-01"  # 该日期之后的数据作为测试集
HOTEL_ID = 1
TOTAL_ROOM = 536
# ===================================

def main():
    print("="*60)
    print("测试已保存的模型")
    print("="*60)
    print(f"模型目录: {EXPERIMENT_DIR}")
    print(f"数据文件: {DATA_FILE}")
    print(f"分割日期: {SPLIT_DATE}")
    print(f"测试集: {SPLIT_DATE} 之后的数据")
    print("="*60)
    print()
    
    # 创建测试器并运行
    tester = SavedModelTester(
        experiment_dir=EXPERIMENT_DIR,
        data_file_path=DATA_FILE,
        split_date=SPLIT_DATE,
        hotel_id=HOTEL_ID,
        total_room=TOTAL_ROOM
    )
    
    results = tester.run()
    
    print()
    print("="*60)
    print("测试成功!")
    print(f"MAE:  {results['mae']:.4f}")
    print(f"RMSE: {results['rmse']:.4f}")
    print(f"MAPE: {results['mape']:.2f}%")
    print(f"R²:   {results['r2']:.4f}")
    print(f"结果文件: {results['output_file']}")
    print("="*60)


if __name__ == "__main__":
    main()
