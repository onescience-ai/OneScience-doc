# OneScience开发案例

## 高分辨率海洋大模型XiHe开发

本案例基于 OneScience 平台，完成了高分辨率海洋大模型 XiHe 的完整复现与训练实践。XiHe 作为全球 1/12° 涡旋分辨率级海洋预报模型，具有输入维度高（2041×4320×96）、计算复杂度大、物理约束强等特点，是验证平台能力的重要标杆。

本次开发实践充分体现了 OneScience 模块化开发的核心优势：

**1. 高复用率，快速搭建**
- 数据加载、Patch 切分恢复、上下采样、掩码工具等基础组件复用率达 **100%**
- 特色模块（Local SIE、Global SIE）均基于平台基础组件（`WindowAttention`、`CrossAttention`、`MLP`）继承或组装实现
- 整体未引入平台外依赖，实现了 AI for Science 大模型的高效快速构建

**2. 灵活扩展，支持特色创新**
- 针对海洋领域的特殊性，通过继承 `WindowAttention` 注入海陆掩码，实现了带物理约束的注意力机制
- 基于 `CrossAttention` 与 `MLP` 组装 Global SIE 模块，捕捉海洋遥相关（Teleconnection）特征
- 通过动态掩码生成函数，解决层级架构中掩码与特征图尺寸适配问题

**3. 并行训练，突破算力瓶颈**
- 支持单卡、单机多卡、多机多卡多种训练模式
- 数据并行与混合精度协同优化，突破单卡显存瓶颈
- 通过 Slurm 调度与分布式环境配置，实现 64 卡大规模并行训练

**4. 精度对齐，验证复现效果**
- 基于 OneScience 复现的 XiHe 模型与官方权重在各海洋变量（海表面温度、盐度、流函数等）上的推理结果可视化对比显示，复现模型精度可接近甚至超越官方权重

**本案例验证了 OneScience 平台在海洋大模型开发场景下的完整支持能力，为后续高分辨率地球科学模型的模块化开发与大规模并行训练提供了可复用的实践范式。**

## 模块化开发

### 1. 数据集接口

基于 OneScience 的 `CMEMSDataset` 标准海洋接口，结合配置文件实现 XiHe 模型的数据集加载。该接口支持高分辨率多通道海洋数据（分辨率：2041×4320），具备高效加载能力，并处理了陆地无效值问题。

#### 数据配置简介
    # 数据拆分比例
    train_ratio: 7
    val_ratio: 2
    test_ratio: 1
  
    img_size: [2041, 4320] # 图像尺寸
    verbose: true         # 是否输出详细信息
    cache: false   # 是否启用缓存

    # 通道变量列表
    channels:
    - "sea_surface_height_above_geoid"
    - "sea_surface_temperature"
    - "sea_water_potential_temperature_1"
    # ... 其他通道

    # 变量映射
    variables:
    - "u10"        # 10m U 风分量
    - "v10"        # 10m V 风分量
    - "uo"         # eastward_sea_water_velocity
    # ... 其他变量

    # 时间配置
    time_range: ["2010-01-01", "2019-12-31"]
    time_steps: 1
    time_res: 24

---

### 2.XiHe模块拆解与OneScience映射实现

在编码前，将 XiHe 的论文逻辑映射为 OneScience 的工程术语，形成清晰的技术路线：

---

#### 2.1 基础组件（直接复用）

| 模型组件          | 逻辑拆解                                  | OneScience 映射方案    | 实现方式                                 |
| ----------------- | ----------------------------------------- | ---------------------- | ---------------------------------------- |
| Input Data        | SST, SSH, T/S/U/V (23 layers), Wind (U/V) | `CMEMSDataset`         | 直接调用数据加载接口                     |
| Patch Partition   | 将高维网格切分为 Token                    | `modules.OneEmbedding` | 直接调用                                 |
| Patch Restoration | 将 Token 复原为原始网格                   | `modules.OneRecovery`  | 直接调用                                 |
| Ocean-Land Mask   | 屏蔽陆地信号的先验知识                    | `modules.func_utils `  | 直接加载静态掩码，并动态适应模型参数尺寸 |
| Downsampling      | 空间下采样                                | `modules.OneSample`    | 直接调用，设置 scale_factor              |
| Upsampling        | 空间上采样                                | `modules.OneSample`    | 直接调用，设置 scale_factor              |

**基础组件复用率：100%**

---

#### 2.2 特色组件（基于平台基础组件二次开发）

| 模型组件                 | 逻辑拆解                             | OneScience 基础组件                                  | 二次开发内容                                                                                                                                                                                                                                                  |
| ------------------------ | ------------------------------------ | ---------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Ocean-Specific Block** | 核心骨干模块，封装局部与全局信息融合 | `nn.Module` 基类，Onescience组件中类`modules.Fuser`  | 调整修改Fuser类，串联 Local SIE 与 Global SIE，管理残差连接与层归一化                                                                                                                                                                                         |
| **Local SIE Module**     | 窗口注意力机制，注入海陆掩码         | `modules.WindowAttention` + `modules.EarthAttention` | 继承 `WindowAttention`，重写 forward 函数，在 Softmax 前注入 Ocean-Land Mask，将陆地位置设为 -inf                                                                                                                                                             |
| **Global SIE Module**    | 全局信息交互（Group Propagation）    | `layers.CrossAttention` + `modules.MLP`              | 80%自研，基于 CrossAttention 与 MLP 组装三阶段流程：<br>• **Phase 1**：Masked Feature Grouping（CrossAttention + Mask）<br>• **Phase 2**：Group Propagation（Token-mixing MLP + Channel-mixing MLP）<br>• **Phase 3**：Ungrouping （CrossAttention + Concat） |


---

#### 2.3 复用统计

| 组件类型             | 数量 | 复用率           | 说明                                              |
| -------------------- | ---- | ---------------- | ------------------------------------------------- |
| 基础组件（直接复用） | 6    | 100%             | 数据加载、Patch处理、上下采样、掩码工具、损失函数 |
| 特色组件（二次开发） | 3    | 基于基础组件构建 | Ocean-Specific Block、Local SIE、Global SIE       |
| 完全自研模块         | 0    | —                | 所有组件均基于平台基础组件实现，无非平台依赖      |

**整体复用率：核心功能 100% 基于 OneScience 平台基础组件实现，特色模块通过继承与组装完成，未引入平台外依赖。**

---

## 并行训练

### 1. 并行配置方案

OneScience平台支持模型并行计算，配置多种并行策略以满足 XiHe 模型（2041×4320 高分辨率输入）的训练需求。

**并行策略组合**：

| 策略类型 | 配置方式                  | 适用场景                      |
| -------- | ------------------------- | ----------------------------- |
| 数据并行 | `DistributedDataParallel` | 多卡/多节点数据并行，梯度同步 |
| 混合精度 | AMP 自动混合精度          | 加速训练，减少显存占用        |
| 梯度累积 | 配置累积步数              | 突破单卡 batch size 限制      |

**关键配置项**：
- 分布式后端：RCCL（DCU 通信）
- 数据并行组大小：按节点数配置

---
### 2. 通用训练脚本

基于 OneScience 平台提供统一的训练入口，支持单卡、单机多卡与多机多卡场景无缝切换。

**脚本功能模块**：
- **环境初始化**：自动检测 GPU 数量，初始化分布式进程组
- **模型封装**：根据配置自动添加 DataParallel 或 ModelParallel 封装
- **数据加载**：分布式采样器（DistributedSampler）自动分配数据分片
- **训练循环**：集成梯度同步、混合精度上下文、checkpoint 保存
- **监控与日志**：自动上报 loss、学习率、GPU 利用率等指标

#### 2.1 单机单卡训练

**脚本配置**：
- 申请 1 张 DCU，设置 `HIP_VISIBLE_DEVICES=0`
- 直接运行 `train.py`，无分布式初始化

**适用场景**：调试、小规模验证、显存测试

---
#### 2.2 单机多卡训练

**脚本配置**：
- 申请 8 张 DCU（`--gres=dcu:8`）
- 使用 `torchrun` 启动，`--nproc_per_node=8`
- `--nnodes=1` 指定单节点训练

**适用场景**：单节点内多卡并行训练，充分利用节点内高速互联

---
#### 2.3 多机多卡训练

**脚本配置**：
- 申请 8 个节点，每节点 8 张 DCU（共 64 卡）
- 使用 `srun` 在所有节点上启动训练
- 自动获取节点列表，第一个节点作为 `MASTER_ADDR` 
- 通过 `export_DDP_vars.sh` 配置分布式环境变量（`WORLD_SIZE`、`RANK`、`LOCAL_RANK`）

**适用场景**：大规模分布式训练，突破单节点显存和算力限制

---
### 3.复现精度对比
- 官方权重与OneScience复现模型各变量预测精度对比：
<div align="center">
  <img src="rmse_comparison.png" width="600" height="300" alt="XiHe 复现结果对比">
</div>
