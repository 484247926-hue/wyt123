# 未来30天预测脚本使用指南

## 📝 功能说明

这是一个独立的预测脚本，可以：
- ✅ 从数据库导入截至指定日期的历史数据
- ✅ 加载已训练的模型和特征处理器
- ✅ 对未来30天进行 T+1 到 T+30 的预测
- ✅ 保存预测结果到CSV文件

## 🚀 快速开始

### 方法1: 使用快速脚本（推荐）

1. **编辑配置**
   打开 `run_prediction.py`，修改以下参数：
   ```python
   EXPERIMENT_DIR = "exp_20251117_185232"  # 您的模型目录
   SPLIT_DATE = "2025-03-01"              # 预测起始日期
   HOTEL_ID = None                         # 酒店ID (可选)
   TOTAL_ROOM = 536                        # 总房间数
   ```

2. **运行预测**
   ```bash
   python run_prediction.py
   ```

### 方法2: 使用命令行参数

```bash
python AlgoScheduler/predict_future.py ^
    --experiment_dir exp_20251117_185232 ^
    --split_date 2025-03-01 ^
    --hotel_id 1 ^
    --total_room 536
```

### 方法3: 在代码中调用

```python
from AlgoScheduler.predict_future import FuturePrediction

predictor = FuturePrediction(
    experiment_dir="exp_20251117_185232",
    split_date="2025-03-01",
    hotel_id=None,
    total_room=536
)

output_file = predictor.run()
print(f"预测结果: {output_file}")
```

## 📋 参数说明

| 参数 | 必填 | 说明 | 示例 |
|------|------|------|------|
| `experiment_dir` | ✅ | 模型目录路径 | `"exp_20251117_185232"` |
| `split_date` | ✅ | 预测起始日期 | `"2025-03-01"` |
| `hotel_id` | ❌ | 酒店ID (多酒店时指定) | `1` 或 `None` |
| `total_room` | ❌ | 总房间数 | `536` (默认) |

## 📁 目录结构要求

模型目录需要包含以下文件：

```
exp_20251117_185232/
├── models/
│   ├── unified_best_model.pkl    # 必需：模型文件
│   ├── unified_scaler.pkl        # 必需：特征标准化器
│   ├── y_scaler.pkl             # 可选：目标值标准化器
│   └── _feature_order           # 可选：特征顺序文件
└── predictions/                  # 自动创建：预测结果目录
    ├── predictions_20251126_120000.csv
    └── prediction_20251126_120000.log
```

## 📊 输出结果

预测结果CSV文件包含以下列：

| 列名 | 说明 |
|------|------|
| `hotel_id` | 酒店ID (如果有) |
| `captureDate` | 数据捕获日期 |
| `target_date` | 目标日期 (预测的日期) |
| `prediction_days` | 预测天数 (1-30) |
| `y_pred0` | 初步预测值 (指数平滑) |
| `predicted_roomSold` | 最终预测值 (模型修正后) |

### 示例输出

```csv
hotel_id,captureDate,target_date,prediction_days,y_pred0,predicted_roomSold
1,2025-03-01,2025-03-02,1,425.3,432.1
1,2025-03-01,2025-03-03,2,428.7,435.2
1,2025-03-01,2025-03-04,3,430.2,437.8
...
```

## 🔧 预测流程

脚本执行以下步骤：

```
1. 加载模型和特征处理器
   ├── unified_best_model.pkl
   ├── unified_scaler.pkl
   ├── y_scaler.pkl (可选)
   └── _feature_order

2. 从数据库加载历史数据
   └── 截至 split_date 的前2年数据

3. 特征工程
   ├── 基础特征提取
   └── 组合特征生成

4. 生成初步预测 (y_pred0)
   └── 使用指数平滑模型

5. 构建统一预测数据集
   └── 合并 T+1 到 T+30 的数据

6. 模型预测
   ├── 特征对齐和标准化
   ├── 模型推理
   └── 两阶段预测合成

7. 保存结果
   ├── CSV文件
   └── 日志文件
```

## ⚙️ 内存优化

脚本已包含内存优化：

- ✅ 自动垃圾回收 (gc.collect)
- ✅ 分批数据处理
- ✅ float32 精度 (减少50%内存)
- ✅ 实时内存监控
- ✅ CPU推理模式 (避免显存问题)

如果仍遇到内存问题：

1. **增加虚拟内存** (参考 `MEMORY_FIX_GUIDE.md`)
2. **关闭其他程序**
3. **分批预测** (修改 `prediction_days_list`)

## 🐛 常见问题

### 1. 找不到模型目录

**错误**: `FileNotFoundError: 模型目录不存在`

**解决**:
```bash
# 查看可用的实验目录
dir exp_* /b

# 使用正确的目录名
python run_prediction.py  # 然后修改 EXPERIMENT_DIR
```

### 2. 数据库连接失败

**错误**: `数据库未返回任何数据`

**解决**:
- 检查 `database.yaml` 配置
- 确认数据库服务运行正常
- 验证日期范围内有数据

### 3. 特征不匹配

**警告**: `缺失特征 (XX个)，用0填充`

**说明**: 这是正常的，脚本会自动处理特征对齐

### 4. 内存不足

**错误**: `DLL load failed` 或 `MemoryError`

**解决**:
1. 运行 `fix_memory.bat`
2. 增加系统虚拟内存
3. 使用 `run_optimized.py` 启动

## 📈 预测质量

预测使用以下策略确保质量：

1. **指数平滑基线** (y_pred0)
   - 捕捉历史趋势
   - 季节性调整

2. **深度学习修正** (Transformer模型)
   - 学习复杂模式
   - 自适应残差修正

3. **智能合成** (两阶段预测)
   - y_final = y_pred0 + residual × boost × damping
   - boost = 25.0 (残差放大)
   - damping = 0.5 (衰减系数)

4. **边界约束**
   - 最小值: 1
   - 最大值: total_room (536)

## 📞 技术支持

如有问题，请查看日志文件：
```
{experiment_dir}/predictions/prediction_YYYYMMDD_HHMMSS.log
```

日志包含详细的执行信息和错误提示。

## 🎯 最佳实践

1. **选择高质量模型**
   - 使用最近训练的模型
   - 查看训练时的MAE/RMSE指标

2. **合理设置split_date**
   - 确保有足够历史数据 (至少1年)
   - 避免特殊日期 (如春节期间)

3. **定期更新模型**
   - 建议每月重新训练
   - 使用最新数据

4. **验证预测结果**
   - 检查预测范围是否合理
   - 对比历史同期数据
   - 关注异常值

## 📝 更新日志

- **2025-11-26**: 初始版本
  - 完整的预测流程
  - 内存优化
  - 详细日志记录
