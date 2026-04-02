# OneScience-DCU安装手册

---

## 📋 目录
1. [开通计算资源](#1-开通计算资源)
2. [环境配置](#2-环境配置)
3. [安装OneScience](#3-安装onescience)
4. [快速开始](#4-快速开始)
5. [支持联系方式](#5-支持联系方式)

---

## 1. 开通计算资源

- **OneScience** 支持在国产算力平台上进行开发
- 注册使用 [国家超算互联网算力资源](https://www.scnet.cn/) 后可在超算互联使用算力
- 请联系文档下方支持人员，进行算力支持

---

## 2. 环境配置

### 第1步: 配置DTK环境

> **说明**: DTK是运行代码的必要环境

**方式一: 使用集群已配置的DTK（推荐）**

- **超算集群**: 执行以下命令查看可用的DTK环境
  ```shell
  module av        #查看可用DTK
  module load ...  #加载适配版本DTK：如25.04.3
  ```

- **SCNET核心一区**: 直接加载25.04.3版本DTK
  ```shell
  module load sghpc-mpi-gcc/26.3  # 加载25.04.3版本
  # 其他版本请咨询运维人员
  ```

**方式二: 手动下载并加载DTK（可选）**

如果集群未提供DTK，可从光合社区手动下载：
- 下载地址: https://download.sourcefind.cn:65024/1/main/DTK-25.04.3
- 下载后按官方指南进行安装和加载

**配置CUDA环境（如需要）**

部分模型需要额外加载CUDA环境：
```shell
source $ROCM_PATH/cuda/env.sh
```

### 第2步: 创建Conda环境

> **重要**: 请使用 Python 3.11 版本

**SCNET核心一区操作步骤**:

```shell
module load sghpcdas/25.6 
conda init bash
source ~/.bashrc
module load sghpc-mpi-gcc/26.3  # 根据需要选择DTK版本
conda create -n $env_name python=3.11
conda activate $env_name
```

### 第3步: 安装DAS软件包

> **说明**: DCU平台必须安装DAS包,建议OneScience安装后用库中脚本安装，安装步骤操作如下：

```shell
conda activate $env_name
cd onescience
bash install_DAS.sh
```

---

## 3. 安装OneScience

### 方式1: 源码安装（推荐）

#### 克隆仓库

**GitHub源**:
```shell
git clone https://github.com/onescience-ai/OneScience.git
cd onescience
```

**Gitee源** (国内用户推荐):
```shell
git clone https://gitee.com/onescience-ai/onescience.git
cd onescience
```

#### 安装依赖

```shell
pip install -c constraints.txt .
```

### 方式2: PyPI安装

```shell
# 敬请期待
Coming soon
```

---

## 环境变量配置

完成安装后，需要激活环境变量（**执行下列命令请注意顺序**）:

```shell
cd onescience
source env.sh
source $ROCM_PATH/cuda/env.sh

# 配置库路径
export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:$CONDA_PREFIX/lib

# 仅需首次执行
source $CONDA_PREFIX/bin/fastpt -E
```

---

## 4. 快速开始

### 安装验证

运行以下Python代码验证安装成功:

```python
import torch
from onescience.models.unet import UNet

# 创建输入张量
inputs = torch.randn(1, 1, 96, 96, 96).cuda()
print("输入形状:", inputs.shape)

# 创建模型
model = UNet(
    in_channels=1,
    out_channels=1,
    model_depth=5,
    feature_map_channels=[64, 64, 128, 128, 256, 256, 512, 512, 1024, 1024],
    num_conv_blocks=2,
).cuda()

# 前向推理
outputs = model(inputs)
print("模型:", model)
print("输出形状:", outputs.shape)
```

**预期输出**: 应能成功创建模型并完成推理

---

## 5. 支持联系方式

如有安装或使用问题，请通过以下方式联系支持人员:

<div align="center">
  <img src="../_static/WeChat.jpg" width="300" height="400" alt="支持人员微信">
</div>

---

**最后更新**: 2026年4月 