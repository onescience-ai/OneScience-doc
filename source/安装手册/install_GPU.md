# OneScience-GPU安装手册

## 自定义安装与配置

### 1. 依赖安装

python版本：
- 气象海洋：测试基于python3.10;
- 生物信息：测试基于Python3.11;
- 材料化学：测试基于Python3.10;
- 流体力学：测试基于Python3.10;

**注意：可能因各个工程的Python版本不同，需按照工程具体需求进行环境安装及测试**


1. 创建新的conda环境后需用如下命令升级pip、setuptools、wheel等包的版本，否则可能出现众多包回溯的问题。

    ```shell
    python -m pip install -U pip setuptools wheel
    ```

2. 部分需要flash-attn、transformer_engine的工程，需要CUDA、cuDNN、python、torch版本互相对应，推荐版本cuda12、cudnn、python==311、transformer_engine==2.6.0、flash-attn==2.6.1，尽量采取源码编译的方式，具体编译方式可参考各个工程的编译要求。
   ```
    pip install torch==2.6.1+cu121 torchvision==0.17.1+cu121 torchaudio==2.6.1
    pip install flash-attn==2.6.1
    pip install transformer_engine==2.6.0
    ```

### 2. 安装OneScience
**安装OneScience并激活其环境变量，推荐首选使用2.2源码安装OneScience**
#### 2.1 从pypi或其它公共源安装 
```shel
pip install onescience-gpu
```

#### **安装分领域的环境**

* 生信领域

  ```shell
  pip install .[bio]
  ```

* CFD领域

  ```shell
  pip install  .[cfd]
  ```

* 材料化学领域

  ```shell
  pip install .[chem]
  ```
 * Earth领域 

   ```shell
   pip install -e .
   ```

#### 2.2 源码安装

```shell
# github
git clone https://github.com/hpccube/OneScience.git

# gitee
git clone https://gitee.com/hpccube/onescience.git 

cd onescience
```

#### 2.3 环境变量生效

**生效数据、模型、计算卡环境变量：source env.sh**

    数据、模型变量及地址：以曙光新一代机器平台508为例：

    数据变量及地址：ONESCIENCE_DATASETS_DIR="/public/onestore/onedatasets"
    模型变量及地址：ONESCIENCE_MODELS_DIR="/public/onestore/onemodels"
计算卡:GPU

### 3. 基础环境安装
```shell
pip install .
```

#### 分领域安装：
**DCU平台：**

* 生信领域

  ```shell
  pip install -c constraints.txt .[bio]
  ```

* CFD领域

  ```shell
  pip install -c constraints.txt .[cfd]
  ```
* 材料化学领域

  ```shell
  pip install -c constraints.txt .[chem]
  ```
 * Earth领域 

   ```shell
   pip install -e .
   ```

**GPU平台：**

* 生信领域

  ```shell
  pip install .[bio]
  ```

* CFD领域

  ```shell
  pip install  .[cfd]
  ```
* 材料化学领域

  ```shell
  pip install .[chem]
  ```
 * Earth领域 

   ```shell
   pip install -e .
   ```

## 快速开始

### 安装测试

```python
>>> import torch
>>> from onescience.models.unet import UNet
>>> inputs = torch.randn(1, 1, 96, 96, 96).cuda()
>>> print("The shape of inputs: ", inputs.shape)
>>> model = UNet(
        in_channels=1,
        out_channels=1,
        model_depth=5,
        feature_map_channels=[64, 64, 128, 128, 256, 256, 512, 512, 1024, 1024],
        num_conv_blocks=2,
    ).cuda()
>>> x = model(inputs)
>>> print("model: ", model)
>>> print("The shape of output: ", x.shape)
```