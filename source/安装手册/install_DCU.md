# OneScience-DCU安装手册

## 开通计算资源
  * OneScience支持在国产算力平台上进行开发，可以注册使用[国家超算互联网算力资源](https://www.scnet.cn/)后，在超算互联使用算力;
  * 请联系文档下方支持人员，进行算力支持；

## 自定义安装与配置

DCU平台： 

1. 配置DTK环境：

   在光合社区下载，下载地址： https://download.sourcefind.cn:65024/1/main/DTK-25.04.3

   需要在运行代码前手动加载DTK环境，在超算集群使用可通过module av查看提供的DTK环境并加载;
   在SCNET核心一区集群内可通过` module load sghpc-mpi-gcc/26.3`直接加载25.04.3版本DTK环境（`其他DTK版本可以询问相关专业人员`）；

   部分模型需要加载cuda环境，可以使用：`source $ROCM_PATH/cuda/env.sh`进行加载；

2. 创建conda环境（请注意创建python3.11版本环境）

   SCNET核心一区conda使用方法：

```shell
  module load sghpcdas/25.6 
  conda init bash
  source ~/.bashrc
  module load sghpc-mpi-gcc/26.3 # 其他DTK版本咨询运维人员
```

3. DAS软件包安装：

在DCU上使用时，需要安装DAS包。

```shell
conda activate 环境
bash install_DAS.sh
```

## 2. 安装OneScience
### 1. 从pypi或其它公共源安装(建议通过2.源码安装)

```shell
Coming soon
```

### 2. 源码安装

```shell
# github
git clone https://github.com/onescience-ai/OneScience.git

# gitee
git clone https://gitee.com/onescience-ai/onescience.git

cd onescience

pip install -c constraints.txt .
```
### 3. 环境变量生效

**生效数据、模型环境变量（执行下述命令请注意顺序）**

```shell
# 加载conda和DTK，方法见上

cd onescience
source env.sh
source $ROCM_PATH/cuda/env.sh
export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:$CONDA_PREFIX/lib
source $CONDA_PREFIX/bin/fastpt -E # 仅需首次执行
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
## 支持人员联系方式

<div align="center">
  <img src="../_static/WeChat.jpg" width="300" height="400" alt="XiHe 复现结果对比">
</div>