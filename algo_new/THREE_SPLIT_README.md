# algorithm_otb 三分割数据集功能说明

## 功能概述

已成功实现 `algorithm_otb.py` 的三分割数据集功能。当 `type=None`（训练模式）时，系统会自动：

1. **按 `split_date` 和 `validation_days` 分割数据为三个集合**：
   - **训练集**：`captureDate < split_date`
   - **测试集**：`split_date <= captureDate < validation_start`
   - **验证集**：`captureDate >= validation_start`（最后 N 天，默认60天）

2. **训练流程**：
   - 在训练集上训练模型
   - 在测试集上进行内部评估（通过 `fit()` 函数内的 `train_test_split`）

3. **验证流程**：
   - 训练完成后，**自动**在验证集上运行模型
   - 在终端和logger文件中输出完整的评估指标（MAE、RMSE、R²等）

## 修改内容

### 1. `load_data()` 函数 (第803行)

**新增参数**：
- `validation_days=60`：验证集时间长度（天数）

**新增功能**：
- 支持 `data_type='test'`：返回测试集
- 三分割逻辑：
  ```python
  validation_start = max_capture_date - timedelta(days=validation_days)
  train_df = df[df['captureDate'] < split_datetime]
  test_df = df[(df['captureDate'] >= split_datetime) & (df['captureDate'] < validation_start)]
  validation_df = df[df['captureDate'] >= validation_start]
  ```

**输出示例**：
```
按分割日期 2025-10-01 和验证集长度 60 天划分数据:
  - 训练集: 95515 行
    时间范围: 2024-05-17 到 2025-09-30
  - 测试集: 0 行
  - 验证集: 10393 行 (最后60天)
    时间范围: 2025-09-22 到 2025-11-21
    实际覆盖天数: 61 天
```

### 2. `main()` 函数 (第4817行)

**新增参数**：
- `validation_days=60`：验证集时间长度（天数）

**新增功能**：
在训练模式下（`type=None` 或非 `'validation'`），训练完成后自动执行验证集评估：

1. 加载验证集数据
2. 进行特征工程
3. 生成验证集的 `y_pred0`（初步预测）
4. 构建验证集统一数据
5. 调用 `validate_unified_model()` 进行评估
6. **输出完整指标到终端和日志文件**

**关键代码位置**：第5767-5878行

### 3. `__main__` 调用 (第5980行)

**更新参数**：
```python
experiment_id = main(
    type=None,  # 训练模式
    train_file=r'D:\AlgoScheduler\algo_new\AlgoScheduler\data\raw\hotel_data_20251121_172433.xlsx',
    split_date='2025-10-01',  # 训练集/测试集分割日期
    data_df=None,
    validation_days=60  # 验证集为最后60天
)
```

## 使用示例

### 示例1：使用默认参数（60天验证集）

```python
experiment_id = main(
    type=None,
    train_file='data.xlsx',
    split_date='2025-10-01'
)
```

### 示例2：自定义验证集长度（90天）

```python
experiment_id = main(
    type=None,
    train_file='data.xlsx',
    split_date='2025-10-01',
    validation_days=90
)
```

### 示例3：仅验证模式（使用已训练模型）

```python
predictions = main(
    type='validation',
    train_file='data.xlsx',
    split_date='2025-10-01',
    validation_days=60
)
```

## 输出指标

训练模式完成后，会在验证集上自动输出以下指标：

### 1. 整体指标
- **MAE** (Mean Absolute Error)
- **RMSE** (Root Mean Square Error)
- **R²** (R-squared)
- **房间占比准确率**

### 2. 分层指标（按预测天数）
每个预测天数（T+1 到 T+29）的独立指标

### 3. 输出位置
- **终端**：实时显示所有指标
- **日志文件**：`algorithms/exp_YYYYMMDD_HHMMSS/experiment.log`
- **CSV文件**：`algorithms/exp_YYYYMMDD_HHMMSS/validation_pred_vs_true.csv`
  - 包含：真实值、预测值、初步预测、残差、观测日期、目标日期

## 数据流程图

```
原始数据 (hotel_data.xlsx)
    ↓
load_data(data_type='train', validation_days=60)
    ↓
训练集 (captureDate < split_date)
    ↓
特征工程 + y_pred0生成
    ↓
训练统一模型 (fit)
    ↓ (自动)
load_data(data_type='validation', validation_days=60)
    ↓
验证集 (最后60天)
    ↓
特征工程 + y_pred0生成
    ↓
验证集评估 (validate_unified_model)
    ↓
输出指标 (MAE, RMSE, R², etc.)
```

## 重要说明

### 1. 测试集为空的情况
如果 `split_date` 距离数据最大日期不足 `validation_days` 天，测试集可能为空（如示例中的0行）。这是正常现象，因为验证集需要占用最后N天的数据。

**解决方案**：
- 调整 `split_date` 使其更早
- 或减少 `validation_days` 的值

### 2. 验证集天数
- 参数 `validation_days=60` 表示验证集包含数据的**最后60天**
- 实际覆盖天数可能为61天（因为包含起始和结束日期）
- 系统会自动记录实际覆盖天数

### 3. 训练+验证的自动流程
当 `type=None` 时，系统会：
1. 先在训练集上训练模型
2. 自动在验证集上评估
3. 输出完整的验证指标

**无需手动调用两次**，一次运行即可完成训练和验证。

## 与原版本的兼容性

### 保持兼容的功能
- `data_type='all'`：返回全部数据（不变）
- `data_type='train'`：返回训练集（行为改变，现在排除验证集）
- `data_type='validation'`：返回验证集（行为改变，现在为最后N天）

### 新增功能
- `data_type='test'`：返回测试集
- `validation_days` 参数：控制验证集长度
- 训练后自动验证：训练完成自动在验证集上评估

## 测试建议

### 1. 检查数据分割
```python
# 查看日志输出
按分割日期 ... 和验证集长度 ... 天划分数据:
  - 训练集: XXX 行 (时间范围: ... 到 ...)
  - 测试集: XXX 行 (时间范围: ... 到 ...)
  - 验证集: XXX 行 (时间范围: ... 到 ...)
```

### 2. 检查验证集指标输出
在日志中查找：
```
训练完成，开始在验证集上进行最终评估
...
验证集整体指标:
  - MAE: X.XXXX
  - RMSE: X.XXXX
  - R²: X.XXXX
```

### 3. 检查CSV输出
验证以下文件存在且包含正确数据：
```
algorithms/exp_YYYYMMDD_HHMMSS/validation_pred_vs_true.csv
```

## 故障排查

### 问题1：验证集为空
**症状**：`- 验证集: 0 行`

**原因**：数据时间范围不足

**解决**：
- 确保数据包含足够的时间跨度
- 减少 `validation_days` 参数值

### 问题2：测试集为空
**症状**：`- 测试集: 0 行`

**原因**：`split_date` 太晚，验证集起始日期早于 `split_date`

**解决**：
- 提前 `split_date`
- 或减少 `validation_days`

### 问题3：没有输出验证指标
**症状**：训练完成但没看到验证集评估结果

**原因**：
- 验证集数据加载失败
- 验证集数据为空

**解决**：
- 检查日志中的 "验证集加载成功" 信息
- 检查是否有 "验证集数据为空或加载失败" 的警告

## 版本信息

- **修改日期**：2025-11-22
- **文件**：`algorithm_otb.py`
- **关键修改行**：
  - `load_data()`: 第803-910行
  - `main()`: 第4817-5878行
  - `__main__`: 第5980-5982行
