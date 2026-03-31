# OneScience-DCU安装手册

## 自定义安装与配置

### 1. 依赖安装

python版本：
- 气象海洋：测试基于python3.10;
- 生物信息：测试基于Python3.11;
- 材料化学：测试基于Python3.10;
- 流体力学：测试基于Python3.10;

**注意：可能因各个工程的Python版本不同，需按照工程具体需求进行环境安装及测试**

1. 配置DTK环境：

   在光合社区下载，下载地址： https://download.sourcefind.cn:65024/1/main/DTK-25.04.3
  
   需要在运行代码前手动加载DTK环境，在超算集群使用可通过module av查看提供的DTK环境并加载，例如新一代机器集群内可通过` module load sghpc-mpi-gcc/25.8`直接加载25.04.3版本DTK环境（`其他DTK版本可以询问相关专业人员`）；
   
   部分模型需要加载cuda环境，可以在计算节点使用：`source $ROCM_PATH/cuda/env.sh`进行加载；
   
2. DAS软件包安装：
    
    在DCU上使用时，下述python包需要使用pip从光合社区下载安装
   
    **注意：DAS包和DTK版本必须对应，下面以DTK 25.04.3为例展示对应的DAS1.7版本安装方法**

   python 3.10版本DAS包：
   
   ```
   pip install https://download.sourcefind.cn:65024/directlink/4/pytorch/DAS1.7/torch-2.5.1+das.opt1.dtk25042-cp310-cp310-manylinux_2_28_x86_64.whl
   pip install https://download.sourcefind.cn:65024/directlink/4/vision/DAS1.7/torchvision-0.20.1+das.opt1.dtk25042-cp310-cp310-manylinux_2_28_x86_64.whl
   pip install https://download.sourcefind.cn:65024/directlink/4/apex/DAS1.6/apex-1.4.0+das.opt1.dtk25041-cp310-cp310-manylinux_2_28_x86_64.whl
   pip install https://download.sourcefind.cn:65024/directlink/4/onnxruntime/DAS1.7/onnxruntime-1.19.2+das.opt1.dtk25042-cp310-cp310-manylinux_2_28_x86_64.whl
   pip install https://download.sourcefind.cn:65024/directlink/4/dgl/DAS1.7/dgl-2.2.1+das.opt1.dtk25042-cp310-cp310-manylinux_2_28_x86_64.whl
   pip install https://download.sourcefind.cn:65024/directlink/4/jax/DAS1.7/jax-0.4.34+das.opt1.dtk25042-py3-none-any.whl
   pip install https://download.sourcefind.cn:65024/directlink/4/jax/DAS1.7/jax_rocm60_pjrt-0.4.34+das.opt1.dtk25042-py3-none-manylinux2014_x86_64.whl
   pip install https://download.sourcefind.cn:65024/directlink/4/jax/DAS1.7/jax_rocm60_plugin-0.4.34+das.opt1.dtk25042-cp310-cp310-manylinux2014_x86_64.whl
   pip install https://download.sourcefind.cn:65024/directlink/4/jax/DAS1.7/jaxlib-0.4.34+das.opt1.dtk25042-cp310-cp310-manylinux2014_x86_64.whl
   pip install https://download.sourcefind.cn:65024/directlink/4/jax_triton/DAS1.7/jax_triton-0.2.0+das.opt1.dtk25042-py3-none-any.whl
   pip install https://download.sourcefind.cn:65024/directlink/4/triton/DAS1.7/triton-3.1.0+das.opt1.dtk25042-cp310-cp310-manylinux_2_28_x86_64.whl
   ```
   
   python 3.11版本DAS包：
   
   ```shell
    pip install https://download.sourcefind.cn:65024/directlink/4/pytorch/DAS1.7/torch-2.5.1+das.opt1.dtk25042-cp311-cp311-manylinux_2_28_x86_64.whl
    pip install https://download.sourcefind.cn:65024/directlink/4/vision/DAS1.7/torchvision-0.22.0+das.opt1.dtk25042-cp311-cp311-manylinux_2_28_x86_64.whl
    pip install https://download.sourcefind.cn:65024/directlink/4/apex/DAS1.7/apex-1.5.0+das.opt1.dtk25042.torch271-cp311-cp311-manylinux_2_28_x86_64.whl
    pip install https://download.sourcefind.cn:65024/directlink/4/onnxruntime/DAS1.7/onnxruntime-1.19.2+das.opt1.dtk25042-cp311-cp311-manylinux_2_28_x86_64.whl
    pip install https://download.sourcefind.cn:65024/directlink/4/jax/DAS1.7/jax-0.4.34+das.opt1.dtk25042-py3-none-any.whl
    pip install https://download.sourcefind.cn:65024/directlink/4/jax/DAS1.7/jax_rocm60_pjrt-0.4.34+das.opt1.dtk25042-py3-none-manylinux2014_x86_64.whl
    pip install https://download.sourcefind.cn:65024/directlink/4/jax/DAS1.7/jax_rocm60_plugin-0.4.34+das.opt1.dtk25042-cp311-cp311-manylinux2014_x86_64.whl
    pip install https://download.sourcefind.cn:65024/directlink/4/jax/DAS1.7/jaxlib-0.4.34+das.opt1.dtk25042-cp311-cp311-manylinux2014_x86_64.whl
    pip install https://download.sourcefind.cn:65024/directlink/4/jax_triton/DAS1.7/jax_triton-0.2.0+das.opt1.dtk25042-py3-none-any.whl
    pip install https://download.sourcefind.cn:65024/directlink/4/triton/DAS1.7/triton-3.1.0+das.opt1.dtk25042-cp311-cp311-manylinux_2_28_x86_64.whl
    pip install https://download.sourcefind.cn:65024/directlink/4/transformer_engine/DAS1.7/transformer_engine-2.7.0+das.opt1.dtk25042-cp311-cp311-manylinux_2_28_x86_64.whl
    pip install https://download.sourcefind.cn:65024/directlink/4/flash_attn/DAS1.7/flash_attn-2.6.1+das.opt1.dtk25042-cp311-cp311-manylinux_2_28_x86_64.whl
    pip install https://download.sourcefind.cn:65024/directlink/4/fastpt/DAS1.7/fastpt-2.2.0+das.dtk25042-cp311-cp311-linux_x86_64.whl
    pip install https://download.sourcefind.cn:65024/directlink/4/dgl/DAS1.7/dgl-2.2.1+das.opt1.dtk25042-cp311-cp311-manylinux_2_28_x86_64.whl
    pip install https://download.sourcefind.cn:65024/directlink/9/onesicence/dtk-25.04.2/bionemo_noodles-0.1.2-cp311-cp311-manylinux_2_28_x86_64.whl
    pip install https://download.sourcefind.cn:65024/directlink/9/onesicence/dtk-25.04.2/nemo_toolkit-2.5.0rc0-py3-none-any.whl
   ```

### 2. 安装OneScience
**安装OneScience并激活其环境变量，推荐首选使用2.2源码安装OneScience**
#### 2.1 从pypi或其它公共源安装 
```shel
pip install onescience-dcu
```

**安装分领域的环境**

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

    数据、模型变量及地址（以曙光新一代机器平台508为例）：

    数据变量及地址：ONESCIENCE_DATASETS_DIR="/public/onestore/onedatasets"
    模型变量及地址：ONESCIENCE_MODELS_DIR="/public/onestore/onemodels"
计算卡：DCU

### 3.基础环境安装
```shell
pip install -c constraints.txt .
```

####  分领域安装：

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