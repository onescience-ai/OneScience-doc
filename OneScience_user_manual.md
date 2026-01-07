<div align="center">
  <img src="./image/logo1-256x256.png" width="300"/>
</div>

<div style="text-align: center;">
   <h1><p>OneScience用户手册</p>
   </h1>
       <b>v0.2.0</b>
</div>


[TOC]



# 项目介绍

OneScience是基于先进的深度学习框架打造的科学计算工具包，旨在通过一系列高度集成的组件加速科学研究和技术开发进程。该工具包包括前沿的数据集、基础模型、预训练模型以及前后处理工具，支持地球科学（气象、海洋）、生命信息（蛋白质、基因）、计算流体、工业仿真以及材料化学等多个领域的研究。

### 项目地址

github开源地址：

https://github.com/hpccube/OneScience

gitee开源地址：

https://gitee.com/hpccube/onescience

### 项目架构

![OneScience项目架构图](./image/arch1.png)

# 在超算互联网使用

超算互联网地址： https://www.scnet.cn/

OneScience应用官方发布店铺：[OneScience科学智能服务](https://www.scnet.cn/ui/mall/detail/shop?id=1846026866430099458)

进入店铺主页，可以在全部商品中查找相关模型，并免费购买使用

![image-20251022183831656](./image/image-20251022183831656.png)

![image-20250603191142046](./image/image-20250603191142046.png)

![image-20250603191458987](./image/image-20250603191458987.png)

商品中提供了完整的示例notebook

超算互联网AI4S介绍页面：https://www.scnet.cn/home/subject/modular/index284.html


# 自定义安装与配置

## 1. 依赖安装

python版本：
- 气象海洋：测试基于python3.10;
- 生物信息：测试基于Python3.11;
- 材料化学：测试基于Python3.10;
- 流体力学：测试基于Python3.10;

**注意：可能因各个工程的Python版本不同，需按照工程具体需求进行环境安装及测试**

DCU平台： 

1. 配置DTK环境：

   在光合社区下载，下载地址： https://download.sourcefind.cn:65024/1/main/DTK-25.04.3
  
   需要在运行代码前手动加载DTK环境，在超算集群使用可通过module av查看提供的DTK环境并加载，例如新一代机器集群内可通过` module load sghpc-mpi-gcc/25.8`直接加载25.04.3版本DTK环境（`其他DTK版本可以询问相关专业人员`）
   
2. DAS软件包安装：在DCU上使用时，下述python包需要使用pip从光合社区下载安装
   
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


## 2. 安装OneScience
#### 1. 从pypi或其它公共源安装(建议通过2.源码安装)

```shell
pip install onescience
```

###### **安装分领域的环境**

* 生信领域

  ```shell
  pip install -c constraints.txt .[bio]
  ```

* CFD领域

  ```shell
  pip install -c constraints.txt .[cfd]
  ```

 * Earth领域 

   ```shell
   pip install .
   ```

#### 2. 源码安装

```shell
# github
git clone https://github.com/hpccube/OneScience.git

# gitee
git clone https://gitee.com/hpccube/onescience.git 

cd onescience

# 基础环境安装
pip install -c constraints.txt .

分领域安装：
    # 生信领域
    pip install -c constraints.txt .[bio]
  
    # CFD领域
    pip install -c constraints.txt .[cfd]

    # Earth领域 
    pip install .
```

# 快速开始

## 安装测试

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

### 

# 多学科案例



## 地球科学（AI for Earth）

### 海洋

#### Oceancast

**模型简介**

该项目实现海浪(海流)细时空分辨率预测，模型参照 [FourCastNet：使用自适应傅里叶神经算子的全球数据驱动高分辨率天气模型](https://arxiv.org/abs/2202.11214) 的代码构建。<br>

OceanCast 是一种全球数据驱动的海浪/海流/洋流预报模型，可提供1° 分辨率的精确超短期全球预测。

OceanCast 可准确预测高分辨率、快速时间尺度变量，例如海浪高度、海浪周期、海浪方向(海表温、海表盐、海面高度或洋流)等。

通过修改conf/oceancast.yaml中待预测的input/output_type，可切换海浪/海流/洋流预报模型

**模型结构**

主要参考FourCastNet中基于傅里叶算子的AFNO网络结构

**数据集准备**

天津集群数据集目录 = /work/home/onescience2025/osdatasets/oceancast/data

用户如自备数据，则需确保数据路径下包含Wave_Direction、Wave_Height、Wave_Period、Wind_U10、Wind_V10(默认进行海浪预测)；

如果进行海流预测，则需要Ocean_SST、Ocean_SSH、Ocean_SSS、Wind_U10、Wind_V10；如果进行洋流预测，则需要Current_EastWard、Current_NorthWard、Wind_U10、Wind_V10；

在运行前，需要在conf/oceancast.yaml中修改相应的数据路径，下面展示数据路径的含义：

```
count_data_path: 'xxx/Wind_U10' ===》用于统计文件数量的文件夹，默认以Wind_U10进行统计
ocean_data_path: 'xxx/' ===========》存放海洋数据的目录，需要包含Wave_*等数据
wind_uv_path: 'xxx/' ==============》存放风数据的目录，需要包含Wind_U10和Wind_V10
wind_data_path: 'xx/'==============》存放转换后风数据的目录，内容由后续data_preprocess.py产生
current_data_path: 'xx/'===========》进行洋流预测时存放洋流数据的位置
```



先通过"python data_preprocess.py"进行数据预处理，预处理得到的数据将自动存放在'wind_data_path/Wind_Cos'、'wind_data_path/Wind_Sin'、'wind_data_path/Wind_Strength'中。

随后通过"python get_means_stds.py"计算均值和标准差，用于数据Z-Score归一化，结果自动存放于工程目录下的means_stds中，目前工程内提供一份均值和标准差，可直接用于训练。



**训练**

用户如需指定可用卡号，需在终端内根据下述命令指定可用卡号(以使用0号卡和2、3号卡为例，展示2个示例命令)，随后再通过sh脚本进行单机单卡、单机多卡以及多机多卡训练；

```
export HIP_VISIBLE_DEVICES=0
export HIP_VISIBLE_DEVICES=2,3
```

单机单卡训练：

```
bash train_single_node_single_device.sh
```

单机多卡训练(默认4卡，可将--nproc_per_node=4中的4改为需要卡数即可)：

```
bash train_single_node_multi_device.sh
```

多机多卡训练：

```
sbatch train_via_slurm.sh
```

运行多机多卡训练前，需确保目录内有logs文件(默认没有该文件夹)

默认每个节点有4卡；

通过修改#SBATCH -N 后面的数字指定节点数，下面以8个节点为例，每个节点4卡，共32卡；


```
#!/bin/bash
#SBATCH -p k100ai
#SBATCH -N 8
#SBATCH --gres=dcu:4
#SBATCH --cpus-per-task=32
#SBATCH --ntasks-per-node=1
#SBATCH -J onescience
#SBATCH -o logs/%j.out
#SBATCH -e logs/%j.out

echo "START TIME: $(date)"

module purge
module load compiler/dtk/25.04 # 替换为自己的DTK

source ~/conda.env # 替换为自己的conda路径，如果默认有conda则可以注释掉本行
conda activate onescience # 替换为自己的conda环境

export NCCL_IB_HCA=mlx5_0
export NCCL_SOCKET_IFNAME=ib0
export HSA_FORCE_FINE_GRAIN_PCIE=1
export OMP_NUM_THREADS=1
export HIP_VISIBLE_DEVICES=0,1,2,3

which python
which hipcc

nodes=$(scontrol show hostnames $SLURM_JOB_NODELIST)
nodes_array=($nodes)

# 第一个节点的地址
master_addr=${nodes_array[0]}

# 主节点的端口（可以根据需要调整）
master_port=29500

# 在每个节点上启动 torchrun
echo SLURM_NNODES=$SLURM_NNODES
echo master_addr=$master_addr
echo master_port=$master_port

srun --nodes=$SLURM_NNODES --ntasks=$SLURM_NNODES torchrun \
            --nnodes=$SLURM_NNODES \
            --node_rank=$SLURM_NODEID \
            --nproc_per_node=4 \
            --rdzv_id=$SLURM_JOB_ID \
            --rdzv_backend=c10d \
            --rdzv_endpoint=$master_addr:$master_port \
            train_oceancast.py
```



**在超算互联网使用**

商品地址： https://www.scnet.cn/ui/mall/detail/goods?type=software&common1=MODEL&id=1870277805564973058

**许可证**

Oceancast 项目（包括代码和模型参数）在Apache 2.0许可下提供，可免费用于学术研究和商业用途。



### 气象

#### FengWu

**模型简介**

如何提高天气预报的时效和准确度，一直是业内的重点课题。随着近年来全球气候变化加剧，极端天气频发，各界对天气预报的时效和精度的期待更是与日俱增。2023年4月7日，上海人工智能实验室联合中国科学技术大学、上海交通大学、南京信息工程大学、中国科学院大气物理研究所及上海中心气象台发布全球中期天气预报大模型“风乌”。基于多模态和多任务深度学习方法构建，AI大模型“风乌”首次实现在高分辨率上对核心大气变量进行超过10天的有效预报，并在80%的评估指标上超越模型GraphCast[1]。此外，“风乌”仅需30秒即可生成未来10天全球高精度预报结果，在效率上大幅优于传统模型。

**模型结构**

“风乌”采用多模态神经网络和多任务自动均衡权重解决多种大气变量表征和相互影响的问题。其针对的大气变量包括：位势、湿度、纬向风速、经向风速、温度以及地表等。“风乌”将这些大气变量看作多模态信息，使用多模态网络结构可以更好地处理这些信息。

研究团队从多任务问题的角度出发，自动学习每个大气变量的重要性，使得多个大气变量之间能够更好地协同优化。为了优化“风乌”的多步预测结果，研究团队提出了“缓存回放”（replay buffer）策略，减少自回归预测误差，提高长期预测的性能。

**数据集准备**

conf/config.yaml默认为本地路径，注释后为曙光新一代机器平台(BW1000)数据集存放路径(真实ERA5数据)

若使用真实数据可选择config中datapipe/dataset/stats_dir、static_dir、data_dir注释后的路径，若使用临时虚拟数据测试模型运行情况，可通过下述python文件得到(目前新一代集群内提供的ERA5数据不足以支撑FengWu训练，仅可通过下述方法测试模型训推过程)；

需确认config中上述3个路径为本地路径，例如设置为'./data/stats'、'./data/static'、'./data/'，程序会自动创建相应文件夹，同时，需要根据work_dcu.sh内容激活conda环境以及加载DTK环境。

```
python tmp_data_generation.py
```

**运行**

work_dcu.sh脚本中，包含训练(单机单卡、单机多卡)、推理以及结果验证(包含误差计算及案例可视化)过程。

相关参数以曙光新一代机器平台(BW1000)为例设置，例如**DTK加载、conda环境激活等**，若在其他平台运行请注意**按照相应平台进行修改**；

单机单卡训练时，激活python train.py；

单机多卡训练时，激活torchrun --nproc_per_node=8 --nnodes=1 --rdzv_id=1000 --rdzv_backend=c10d --max_restarts=0 --master_addr="localhost" --master_port=29500 train.py

推理时(单机单卡)，激活python inference.py (结果存放在./result/文件夹下)

结果验证时，激活python result.py，支持通过指定日期及变量进行可视化(需确保'./result/'内包含改日期以及config内包含该变量)。

激活(即取消注释)相应模块后，通过下述命令运行

```
bash work_dcu.sh
```

work_slurm.sh脚本负责集群训练，DTK加载、conda激活等同单机运行脚本，队列名以新一代集群为例设置；

请注意，在使用集群训练时，**请确保#SBATCH -o 后的路径存在**，默认为logs，需手动创建文件夹，提交作业方式如下：

```
sbatch work_slurm.sh
```

**模型快速部署测试方法**

1. 在train.py中的第136、173行附近(即训练、验证循环的最后一行)添加break快速跳过一轮训练，同时，将config中model/max_epoch设为1实现快速得到模型权重文件；
2. 在inference最后添加if j == 10: break实现快速退出得到推理结果

**许可证**

FengWu项目（包括代码和模型参数）在Apache 2.0许可下提供，可免费用于学术研究和商业用途。



#### FourCastNet

**模型简介**

FourCastNet 是傅立叶预报神经网络的简称，它是一个全球数据驱动天气预报模型，能以 0.25∘ 的分辨率提供准确的全球中短程预报。FourCastNet 可准确预报高分辨率、快速时间尺度的变量，如地表风速、降水和大气水汽。它对规划风能资源、预测热带气旋、热带气旋和大气河流等极端天气事件具有重要意义。对于大尺度变量，FourCastNet 可在短时间内达到最先进的数值天气预报（NWP）模式 ECMWF 综合预报系统（IFS）的预报精度，而对于包括降水在内的具有复杂精细尺度结构的变量，FourCastNet 的预报精度则优于 ECMWF 综合预报系统。FourCastNet 在不到 2 秒的时间内就能生成一周的预报，比 IFS 快了几个数量级。

**模型结构**

FourCastNet使用AFNO模型。该模型网络体系结构是为高分辨率输入而设计的，以ViT为骨干网，并结合了李宗义等人提出的傅里叶神经算子(FNO)。该模型学习函数空间之间的映射，从而求解一系列非线性偏微分方程。 AFNO模型的独创性在于，它将空间混合操作转换为傅里叶变换，混合不同令牌的信息，将特征从空域转换为频域，并对频域特征应用全局可学习滤波器。空间混合复杂度有效地降低到O(NlogN)，其中N是token的数量。

**数据集准备**

conf/config.yaml默认为本地路径，注释后为曙光新一代机器平台(BW1000)数据集存放路径(真实ERA5数据)

若使用真实数据需将config中datapipe/dataset/stats_dir、static_dir、data_dir替换为注释后的路径，若使用临时虚拟数据测试模型运行情况，可通过下述python文件得到(目前新一代集群内的ERA5数据可以支撑FourCastNet训练，也可通过下述方法测试模型训推过程)；

需确认config中上述3个路径为本地路径，例如设置为'./data/stats'、'./data/static'、'./data/'，程序会自动创建相应文件夹，同时，需要根据work_dcu.sh内容激活conda环境以及加载DTK环境。

```
python tmp_data_generation.py
```

**运行**

work_dcu.sh脚本中，包含训练(单机单卡、单机多卡)、推理以及结果验证(包含误差计算及案例可视化)过程。

相关参数以曙光新一代机器平台(BW1000)为例设置，例如**DTK加载、conda环境激活等**，若在其他平台运行请注意**按照相应平台进行修改**；

单机单卡训练时，激活python train.py；

单机多卡训练时，激活torchrun --nproc_per_node=8 --nnodes=1 --rdzv_id=1000 --rdzv_backend=c10d --max_restarts=0 --master_addr="localhost" --master_port=29500 train.py

推理时(单机单卡)，激活python inference.py (结果存放在./result/文件夹下)

结果验证时，激活python result.py，支持通过指定日期及变量进行可视化(需确保'./result/'内包含改日期以及config内包含该变量)。

激活(即取消注释)相应模块后，通过下述命令运行

```
bash work_dcu.sh
```

work_slurm.sh脚本负责集群训练，DTK加载、conda激活等同单机运行脚本，队列名以新一代集群为例设置；

请注意，在使用集群训练时，**请确保#SBATCH -o 后的路径存在**，默认为logs，需手动创建文件夹，提交作业方式如下：

```
sbatch work_slurm.sh
```

**模型快速部署测试方法**

1. 在train.py中的第113、140行附近(即训练、验证循环的最后一行)添加break快速跳过一轮训练，同时，将config中model/max_epoch设为1实现快速得到模型权重文件。
2. 在inference最后添加if j == 10: break实现快速退出得到推理结果

**在超算互联网使用**

商品地址： https://www.scnet.cn/ui/mall/detail/goods?type=software&common1=MODEL&id=1872488521565286401&resource=MODEL

**许可证**

FourCastNet项目（包括代码和模型参数）在Apache 2.0许可下提供，可免费用于学术研究和商业用途。



#### Fuxi

**模型简介**

Fuxi模型是由复旦大学的研究人员开发的一个基于数据驱动的全球天气预报模型，它摒弃了传统复杂的微分方程，转而通过多阶段机器学习架构，可提供15天的全球预报。时间分辨率为6小时，空间分辨率为0.25°，相当于赤道附近约25公里 x 25公里的范围，使用ECMWF39年的ERA5再分析数据集训练，在15天预报尺度上实现了效率与精度的双重突破。

**模型结构**

基本的伏羲模型体系结构由三个主要组件组成，Cube Embedding、U-Transformer(Swin-Transformer)和全连接层。输入数据结合了上层空气和地表变量，并创建了一个维度为69×720×1440的数据立方体，以一个时间步作为一个step。高维输入数据通过联合时空Cube Embedding进行维度缩减，转换为C×180×360。Cube Embedding的主要目的是减少输入数据的时空维度，减少冗余信息。随后，U-Transformer处理嵌入数据，并使用简单的全连接层进行预测，输出首先被重塑为69×720×1440。

**数据集准备**

conf/config.yaml默认为本地路径，注释后为曙光新一代机器平台(BW1000)数据集存放路径(真实ERA5数据)

若使用真实数据需替换config中datapipe/dataset/stats_dir、static_dir、data_dir为注释后的路径，若使用临时虚拟数据测试模型运行情况，可通过下述python文件得到(目前新一代集群内提供的ERA5数据可以支撑FuXi训练，也可通过下述方法快速测试模型训推过程)；

需确认config中上述3个路径为本地路径，例如设置为'./data/stats'、'./data/static'、'./data/'，程序会自动创建相应文件夹，同时，需要根据work_dcu.sh内容激活conda环境以及加载DTK环境。

```
python tmp_data_generation.py
```

**运行**

work_dcu.sh脚本中，包含训练(单机单卡、单机多卡)、推理以及结果验证(包含误差计算及案例可视化)过程。

相关参数以曙光新一代机器平台(BW1000)为例设置，例如**DTK加载、conda环境激活等**，若在其他平台运行请注意**按照相应平台进行修改**；

fuxi分为4个版本，**base、short、medium、以及long**，分别对应单步预测、短期(5天)预测、中期(10天)预测、长期(15天)预测。

因此fuxi的整个训练流程与其他模型有所差异，具体顺序如下：

**训练base模型--->训练short模型--->推理short模型--->训练medium模型--->推理medium模型--->训练long模型--->推理long模型**；

**base模型推理**只需安排在训练base模型之后即可，与其他微调模型无必要先后顺序；

在work_dcu.sh脚本中，标明了相应顺序及执行命令，包括4个训练(单机单卡、单机多卡)、4个推理以及4个结果验证，下面以base模型为例

单机单卡训练时，激活python train_base.py；

单机多卡训练时，激活torchrun --nproc_per_node=8 --nnodes=1 --rdzv_id=1000 --rdzv_backend=c10d --max_restarts=0 --master_addr="localhost" --master_port=29500 train_base.py；

推理时(单机单卡)，激活python inference.py base (结果存放在./result/base/data/文件夹下)；

结果验证时，激活python result.py base；支持通过指定日期及变量进行可视化(需确保'./result/{mode]}'内包含改日期以及config内包含该变量)。

激活(取消注释)相应模块后，通过下述命令运行

```
bash work_dcu.sh
```

work_slurm.sh脚本负责集群训练，DTK加载、conda激活等同单机运行脚本，队列名以新一代集群为例设置；

请注意，在使用集群训练时，**请确保#SBATCH -o 后的路径存在**，默认为logs，需手动创建文件夹，提交作业方式如下：

```
sbatch work_slurm.sh
```

**模型快速部署测试方法**

1. 以train_base.py为例，修改第125、150行附近(即训练、验证循环的最后一行)添加break快速跳过一轮训练，下述代码来实现快速截断，同时，将config中model/max_epoch设为1实现快速得到模型权重文件。
2. 在inference最后添加if j == 10: break实现快速退出得到推理结果

**许可证**

Fuxi项目（包括代码和模型参数）在Apache 2.0许可下提供，可免费用于学术研究和商业用途。



#### GraphCast 

**模型简介**

Graphcast是谷歌Deepmind提出的一种用于全球中期天气预报的的方法，同时支持包括预测热带气旋路径、大气河流和极端气温在内的应用。该模型将地球天气的两个最新状态(当前时间和六个小时前)作为输入，并预测六小时后的天气状态。一个单独的天气状态由一个0.25维度/经度网格(721x1440)表示，这相当于赤道上大约28x28公里的分辨率，其中每个网格点代表一组地面和大气变量。本项目是利用torch框架对GraphCast的重构版本，主要用于模型训练。

**模型结构**

Graphcast是一种基于机器学习的天气预报大模型，性能优于世界上最准确的机器学习天气预报系统。Deepmind以编码-处理-解码的方式使用图神经网络(Graph Neural Network，GNN)来创建一个自回归模型。 Graphcast三阶段模拟过程如下： 1）第一阶段：编码阶段基于单个GNN将输入网格上表示为节点属性的变量映射到多网格图表示上的学习节点。 2）第二阶段：处理器阶段使用16个非共享GNN层来在多网格上执行学习信息传递，使得能够以很少的消息传递步骤进行有效的本地和远程信息传递。 3）第三阶段：解码器将来自多网格表示的第二阶段最终学习到的特征映射回纬度-经度网格，与第一阶段类似使用单个GNN层，并将输出预测作为残差更新最新的输入状态。

**数据集准备**

conf/config.yaml默认为本地路径，注释后为曙光新一代机器平台(BW1000)数据集存放路径(真实ERA5数据)

若使用真实数据需替换config中datapipe/dataset/stats_dir、static_dir、data_dir为注释后的路径，若使用临时虚拟数据测试模型运行情况，可通过下述python文件得到(目前新一代集群内提供的ERA5数据可以支撑FuXi训练，也可通过下述方法快速测试模型训推过程)；

需确认config中上述3个路径为本地路径，例如设置为'./data/stats'、'./data/static'、'./data/'，程序会自动创建相应文件夹，同时，需要根据work_dcu.sh内容激活conda环境以及加载DTK环境。

```
python tmp_data_generation.py
```

首先需要运行compute_time_diff_std.py以及get_data_json.py在目录下得到time_diff_std.npy以及data.json；

请注意，如果使用虚拟数据快速测试，可在compute_time_diff_std.py文件的34行添加if k == 10: break；

若添加该代码，请务必在37行添加std[:] = 1，否则会出现train loss = nan现象。

```
python compute_time_diff_std.py
python get_data_json.py
```

**运行**

work_dcu.sh脚本中，包含训练(单机单卡、单机多卡)、推理以及结果验证(包含误差计算及案例可视化)过程。

相关参数以曙光新一代机器平台(BW1000)为例设置，例如**DTK加载、conda环境激活等**，若在其他平台运行请注意**按照相应平台进行修改**；

单机单卡训练时，激活python train.py；

单机多卡训练时，激活torchrun --nproc_per_node=8 --nnodes=1 --rdzv_id=1000 --rdzv_backend=c10d --max_restarts=0 --master_addr="localhost" --master_port=29500 train.py；

单机单卡微调时，激活\# python finetune.py；

单机多卡微调时，激活torchrun --nproc_per_node=8 --nnodes=1 --rdzv_id=1000 --rdzv_backend=c10d --max_restarts=0 --master_addr="localhost" --master_port=29500 finetune.py；

推理时(单机单卡)，激活python inference.py (结果存放在./result/文件夹下)；

结果验证时，激活python result.py；支持通过指定日期及变量进行可视化(需确保'./result/'内包含改日期以及config内包含该变量)

激活(取消注释)相应模块后，通过下述命令运行

```
bash work_dcu.sh
```

work_slurm.sh脚本负责集群训练，DTK加载、conda激活等同单机运行脚本，队列名以新一代集群为例设置；

请注意，在使用集群训练时，**请确保#SBATCH -o 后的路径存在**，默认为logs，需手动创建文件夹，提交作业方式如下：

```
sbatch work_slurm.sh
```

**模型快速部署测试方法**

1. 在train.py中的第213行附近(即训练、验证循环的最后一行)添加break快速跳过一轮训练，在231行添加exit()快速推出来实现快速截断。
2. 在inference最后添加if j == 10: break实现快速退出得到推理结果

**许可证**

Graphcast项目（包括代码和模型参数）在Apache 2.0许可下提供，可免费用于学术研究和商业用途。



#### NowcastNet



#### Pangu-Weather

**模型简介**

华为云盘古气象大模型是首个精度超过传统数值预报方法的AI模型，速度相比传统数值预报提速10000倍以上。目前，盘古气象大模型能够提供全球气象秒级预报，其气象预测结果包括位势、湿度、风速、温度、海平面气压等，可以直接应用于多个气象研究细分场景，欧洲中期预报中心和中央气象台等都在实测中发现盘古预测的优越性。

**模型结构**

使用引入地球坐标的3D Transformer、Swin transformer以加速计算过程并且减少了网络深度和宽度以适配硬件。

**数据集准备**

conf/config.yaml默认为本地路径，注释后为曙光新一代机器平台(BW1000)数据集存放路径(真实ERA5数据)

若使用真实数据需替换config中datapipe/dataset/stats_dir、static_dir、data_dir为注释后的路径，若使用临时虚拟数据测试模型运行情况，可通过下述python文件得到(目前新一代集群内提供的ERA5数据可以支撑Pangu-Weather训练，也可通过下述方法快速测试模型训推过程)；

需确认config中上述3个路径为本地路径，例如设置为'./data/stats'、'./data/static'、'./data/'，程序会自动创建相应文件夹，同时，需要根据work_dcu.sh内容激活conda环境以及加载DTK环境。

```
python tmp_data_generation.py
```

**运行**

work_dcu.sh脚本中，包含训练(单机单卡、单机多卡)、推理以及结果验证(包含误差计算及案例可视化)过程。

相关参数以曙光新一代机器平台(BW1000)为例设置，例如**DTK加载、conda环境激活等**，若在其他平台运行请注意**按照相应平台进行修改**；

单机单卡训练时，激活python train.py；

单机多卡训练时，激活torchrun --nproc_per_node=8 --nnodes=1 --rdzv_id=1000 --rdzv_backend=c10d --max_restarts=0 --master_addr="localhost" --master_port=29500 train.py

推理时(单机单卡)，激活python inference.py (结果存放在./result/文件夹下)

结果验证时，激活python result.py，支持通过指定日期及变量进行可视化(需确保'./result/'内包含改日期以及config内包含该变量)。

激活(即取消注释)相应模块后，通过下述命令运行

```
bash work_dcu.sh
```

work_slurm.sh脚本负责集群训练，DTK加载、conda激活等同单机运行脚本，队列名以新一代集群为例设置；

请注意，在使用集群训练时，**请确保#SBATCH -o 后的路径存在**，默认为logs，需手动创建文件夹，提交作业方式如下：

```
sbatch work_slurm.sh
```

**模型快速部署测试方法**

1. 在train.py中的第136、170行附近(即训练、验证循环的最后一行)添加break快速跳过一轮训练，同时，将config中model/max_epoch设为1实现快速得到模型权重文件。
2. 在inference最后添加if j == 10: break实现快速退出得到推理结果

**许可证**

Pangu_weather项目（包括代码和模型参数）在Apache 2.0许可下提供，可免费用于学术研究和商业用途。



## 生命科学 （AI for Life）

#### Protenix

**模型简介**

Protenix是字节跳动AML AI4Science团队开发的一款基于PyTorch框架的生物分子结构预测模型。作为AF3的可训练复现且完全开源的项目，Protenix成功打破了AlphaFold3在实际应用领域的局限性。研究人员不仅可以使用该模型生成新的预测结果，还能针对特定应用场景对模型进行微调。Protenix在不同分子类型的结构预测中表现出色，其预测效果与AlphaFold3、AlphaFold-Multimer 2.3和RoseTTAFold2NA相比具有竞争力。

**模型结构**

主要参考AlphaFold3网络结构： 

![](./image/alphafold3-architecture.png)

**数据集准备**

训练及推理数据集已存放在**`**/public/SothisAI/sharingCenter/data/easyscience/protenix**`**目录，当前环境可访问。  

该数据集大小约 1T，数据集目录结构如下，数据集路径由**`**./configs/configs_data.py**`**文件中**`** DATA_ROOT_DIR**`** 指定。

```shell
├── components.v20240608.cif  *# ccd源文件，可用于推理*
├── components.v20240608.cif.rdkit_mol.pkl  *# 由 ccd 源文件生成的 RDKit Mol 对象可用于推理*
├── indices  *# chain 或者 interface 条目*
├── mmcif  *# raw mmcif data*
├── mmcif_bioassembly  *# 预处理的wwPDB结构数据*
├── mmcif_msa  *# msa文件*
├── posebusters_bioassembly  *# 预处理的posebusters结构数据*
├── posebusters_mmcif  *# raw mmcif data*
├── recentPDB_bioassembly  *# 预处理的recentPDB结构数据*
└── seq_to_pdb_index.json  *# 序列到PDB ID的映射文件*
```

微调数据集示例列表可查看文件 *./ft_datasets/finetune_subset.txt*。  

推理需要输入json文件可参考文件 *./infer_datasets/example.json*。

**训练**

**单卡训练**

```shell
sh train_demo.sh
```
脚本内容：
```shell

export PYTHONPATH=$(pwd):$PYTHONPATH
export DATA_ROOT_DIR=/public/onestore/onedatasets/protenix/
export HIP_VISIBLE_DEVICES=2 # 指定运行gpu

python3 ./runner/train.py \
--run_name protenix_train \
--seed 42 \
--base_dir ./output \
--dtype bf16 \
--project protenix \
--use_wandb false \
--diffusion_batch_size 48 \
--eval_interval 400 \
--log_interval 50 \
--checkpoint_interval 400 \
--ema_decay 0.999 \
--train_crop_size 384 \
--max_steps 100000 \
--warmup_steps 2000 \
--lr 0.001 \
--sample_diffusion.N_step 20 \
--data.train_sets weightedPDB_before2109_wopb_nometalc_0925 \
--data.test_sets recentPDB_1536_sample384_0925,posebusters_0925 \
--data.posebusters_0925.base_info.max_n_token 768

```

`train_demo.sh`脚本主要参数设置说明，暂不支持`USE_DEEPSPEED_EVO_ATTTENTION`和`fast_layernorm`功能，默认不开启。

DATA_ROOT_DIR：设置数据集路径
PYTHONPATH：添加当前路径到PYTHONPATH路径中
HIP_VISIBLE_DEVICES：指定在哪张显卡上运行，默认0号显卡

- run_name：模型名称，训练阶段名称为`protenix_train`
- seed：随机种子，确保训练过程可复现。默认42
- base_dir：输出保存路径，默认`output`
- dtype：训练精度，`bf16`和`fp32`可选
- project：项目名称，默认`protenix`
- use_wandb：是否使用`wandb`在线记录训练过程，`True`或`False`
- diffusion_batch_size：`diffusion`模块输入批次，默认48
- eval_interval：每`eval_interval`个step进行一次`eval`
- log_interval：每`log_interval`个step输出一次`loss`相关信息
- checkpoint_interval：每`checkpoint_interval`个step保存一次模型权重
- ema_decay：EMA 的衰减率，默认值为 0.999
- train_crop_size：训练裁剪大小，默认384
- max_steps：最大训练步数
- sample_diffusion.N_step：评估过程中，扩散过程的步数，默认设置 20，以提高效率
- data.train_sets：训练数据集，详细设置可参考文件`onescience/examples/biosciences/protenix/configs/configs_data.py`
- data.test_sets：评估数据集，多个数据集可用逗号分开
- data.posebusters_0925.base_info.max_n_token 768：限制`posebusters_0925`数据集只对`token<=768`的数据进行评估，加快评估过程

**单节点多卡训练**
```shell
export PYTHONPATH=$(pwd):$PYTHONPATH
export DATA_ROOT_DIR=/public/onestore/onedatasets/protenix/
# 指定运行gpu，比如使用四张卡
nproc_per_node=4
export HIP_VISIBLE_DEVICES=0,1,2,3

torchrun --nnodes=1 --nproc_per_node=$nproc_per_node --master_port=25003 ./runner/train.py \
--run_name protenix_train \
--seed 42 \
--base_dir ./output \
--dtype bf16 \
--project protenix \
--use_wandb false \
--diffusion_batch_size 48 \
--eval_interval 400 \
--log_interval 50 \
--checkpoint_interval 400 \
--ema_decay 0.999 \
--train_crop_size 384 \
--max_steps 100000 \
--warmup_steps 2000 \
--lr 0.001 \
--sample_diffusion.N_step 20 \
--data.train_sets weightedPDB_before2109_wopb_nometalc_0925 \
--data.test_sets recentPDB_1536_sample384_0925,posebusters_0925 \
--data.posebusters_0925.base_info.max_n_token 768

```

**单卡微调**

```shell
sh finetune_demo.sh
```
脚本内容：
```shell
# wget -P /af3-dev/release_model/ https://af3-dev.tos-cn-beijing.volces.com/release_model/model_v0.5.0.pt
checkpoint_path="/public/onestore/onemodels/Protenix/model_v0.5.0.pt"

export PYTHONPATH=$(pwd):$PYTHONPATH
export DATA_ROOT_DIR=/public/onestore/onedatasets/protenix/
export HIP_VISIBLE_DEVICES=1 # 指定运行gpu

python3 ./runner/train.py \
--run_name protenix_finetune \
--seed 42 \
--base_dir ./output \
--dtype bf16 \
--project protenix \
--use_wandb false \
--diffusion_batch_size 48 \
--eval_interval 400 \
--log_interval 50 \
--checkpoint_interval 400 \
--ema_decay 0.999 \
--train_crop_size 384 \
--max_steps 100000 \
--warmup_steps 2000 \
--lr 0.001 \
--sample_diffusion.N_step 20 \
--load_checkpoint_path ${checkpoint_path} \
--load_ema_checkpoint_path ${checkpoint_path} \
--data.train_sets weightedPDB_before2109_wopb_nometalc_0925 \
--data.weightedPDB_before2109_wopb_nometalc_0925.base_info.pdb_list ft_datasets/finetune_subset.txt \
--data.test_sets recentPDB_1536_sample384_0925,posebusters_0925

```

`finetune_demo.sh`暂不支持`USE_DEEPSPEED_EVO_ATTTENTION`和`fast_layernorm`功能，默认不开启。微调过程大多参数与训练脚本中设置一致，下面仅介绍不同于训练过程的参数设置：

- checkpoint_path：预训练权重文件路径
- run_name：模型名称，微调阶段名称为`protenix_finetune`
- load_checkpoint_path：预训练权重文件路径
- load_ema_checkpoint_path：设置同`load_checkpoint_path`
- data.weightedPDB_before2109_wopb_nometalc_0925.base_info.pdb_list：微调数据集列表



**单节点多卡微调**

```shell
# wget -P /af3-dev/release_model/ https://af3-dev.tos-cn-beijing.volces.com/release_model/model_v0.5.0.pt
checkpoint_path="/public/onestore/onemodels/Protenix/model_v0.5.0.pt"

export PYTHONPATH=$(pwd):$PYTHONPATH
export DATA_ROOT_DIR=/public/onestore/onedatasets/protenix/
# 指定运行gpu，比如使用四张卡
nproc_per_node=4
export HIP_VISIBLE_DEVICES=0,1,2,3

torchrun --nnodes=1 --nproc_per_node=$nproc_per_node --master_port=25003 ./runner/train.py \
--run_name protenix_finetune \
--seed 42 \
--base_dir ./output \
--dtype bf16 \
--project protenix \
--use_wandb false \
--diffusion_batch_size 48 \
--eval_interval 400 \
--log_interval 50 \
--checkpoint_interval 400 \
--ema_decay 0.999 \
--train_crop_size 384 \
--max_steps 100000 \
--warmup_steps 2000 \
--lr 0.001 \
--sample_diffusion.N_step 20 \
--load_checkpoint_path ${checkpoint_path} \
--load_ema_checkpoint_path ${checkpoint_path} \
--data.train_sets weightedPDB_before2109_wopb_nometalc_0925 \
--data.weightedPDB_before2109_wopb_nometalc_0925.base_info.pdb_list ft_datasets/finetune_subset.txt \
--data.test_sets recentPDB_1536_sample384_0925,posebusters_0925

```

**多节点训练**

slurm提交

```shell
sbatch  slurm脚本
```

**推理**

```shell
sh inference_demo.sh
```
脚本内容：
```shell
N_sample=5
N_step=200
N_cycle=10
seed=101
use_deepspeed_evo_attention=false
input_json_path="./infer_datasets/example.json"
# wget -P /af3-dev/release_model/ https://af3-dev.tos-cn-beijing.volces.com/release_model/model_v0.5.0.pt
load_checkpoint_path="/public/onestore/onemodels/Protenix/model_v0.5.0.pt"
dump_dir="./output"

export PYTHONPATH=$(pwd):$PYTHONPATH
export DATA_ROOT_DIR=/public/onestore/onedatasets/protenix/
export HIP_VISIBLE_DEVICES=0 # 指定运行gpu
python3 runner/inference.py \
--seeds ${seed} \
--dtype bf16 \
--num_workers 8 \
--load_checkpoint_path ${load_checkpoint_path} \
--dump_dir ${dump_dir} \
--input_json_path ${input_json_path} \
--model.N_cycle ${N_cycle} \
--sample_diffusion.N_sample ${N_sample} \
--sample_diffusion.N_step ${N_step}

```
`inference_demo.sh`脚本主要参数设置说明，暂不支持`USE_DEEPSPEED_EVO_ATTTENTION`和`fast_layernorm`功能，默认不开启。

DATA_ROOT_DIR：设置数据集路径
PYTHONPATH：添加当前路径到PYTHONPATH路径中
HIP_VISIBLE_DEVICES：指定在哪张显卡上运行，默认0号显卡
- input_json_path：输入json文件路径
- dtype：推理精度，`bf16`和`fp32`可选
- num_workers：默认16，可根据测试环境cpu资源进行增减
- dump_dir：推理结果保存路径
- model.N_cycle：推理循环次数，默认10
- sample_diffusion.N_sample：推理生成样本个数，默认5
- sample_diffusion.N_step: 评估过程中，扩散过程的步骤数减少到`sample_diffusion.N_step`个以提高效率，默认200
- checkpoint_path: 设置进行微调的预训练模型路径

**在超算互联网使用**

商品地址：[Protenix训练推理](https://www.scnet.cn/ui/mall/detail/goods?type=software&common1=MODEL&shopId=1846026866430099458&id=1870497197062049794&resource=MODEL&keyword=Protenix%E8%AE%AD%E7%BB%83%E6%8E%A8%E7%90%86)

**许可证**

Protenix 项目（包括代码和模型参数）在[Apache 2.0](https://github.com/bytedance/Protenix/blob/main/LICENSE)许可下提供，可免费用于学术研究和商业用途。



#### EVO2

**模型简介**

Evo2 是一款面向基因组的基础模型，基于 **StripedHyena 2** 架构，支持**最长百万碱基上下文**，在大规模基因组数据集 **OpenGenome2** 上训练，覆盖细菌、古菌和真核等多类物种。模型提供 **7B** 和 **40B** 等版本，具备强大的长序列建模能力，可应用于变异效应预测、基因组设计和跨尺度序列分析。Evo2 已集成至本项目，支持高性能推理和微调，适合科研与实际生物学应用场景。

**模型结构**

![](./image/evo2.jpg)

**环境安装**

```shell
conda create -n your-name python=3.11 -y
pip install packages of constraints.txt  # 安装dcu适配库
pip install -c constraints.txt .[bio]
```

**数据集准备**

OpenGenome2 官方提供了两种格式的数据，该数据集大小约 2.5T，OpenGenome2[数据下载地址](https://modelscope.cn/datasets/arcinstitute/opengenome2)：

1. **原始 FASTA 文件**

  - 包含原始基因组序列，需要用户自行进行转录、反转录、序列互补、序列反转等预处理操作。
  - 适合需要 灵活处理 DNA 序列的研究场景。

**依赖工具**：  
- **`bionemo-noodles`**：基于 `noodles` 的 Python 封装，扩展了 **FAIDX (FASTA indexer)**，支持内存映射 (memmap)，可高效进行 FASTA 文件的随机访问。  
- 常用函数：  
  - `back_transcribe_sequence`: RNA → DNA 反转录  
  - `transcribe_sequence`: DNA → RNA 转录  
  - `complement_sequence`: DNA 序列互补链  
  - `reverse_sequence`: DNA 序列反转  

```shell
# shell 脚本
bash tools/data_process/preprocess_data_fasta.sh
# Python 脚本
python tools/data_process/preprocess_data_fasta.py -c <CONFIG_PATH>
```
2. **预处理好的 JSON 文件**

  - 官方已经对原始数据做了初步处理。
  - 仅需进行轻量级处理，例如数据读取、tokenizer 转换、样本长度填充（padding）等操作。
  - 适合快速实验。
```bash
python preprocess_data_json.py \
    --input "$INPUT_FILE" \
    --output-prefix "$OUTPUT_PREFIX" \
    --tokenizer-type CharLevelTokenizer \
    --dataset-impl mmap \
    --append-eod \
    --enforce-sample-length 8192 \
    --workers 8 \
    --log-interval 100
```

**模型转换**

- 将单个 PyTorch 或 ZeRO-1 的 checkpoint（.pt 文件）转换为 NeMo2 格式
- 模型转化的脚本位置
  `onescience/examples/biosciences/evo2/tools/checkpoint_convert/convert_to_nemo.py`
- 实用示例
  `python tools/checkpoint_convert/convert_to_nemo.py --model-path <CKPT_FILE> --output-dir <OUTPUT_DIR>  --model-size <MODEL_SIZE>`

7B **脚本示例**

```bash
srun python tools/checkpoint_convert/convert_to_nemo.py \
  --model-path checkpoint/evo2_savanna_7b/savanna_evo2_7b.pt \
  --output-dir /work/share/ac8hkycjba/osmodels/evo2/nemo_model/nemo_evo2_7b \
  --model-size 7b_arc_longcontext 
```

**注意事项**

1. **模型权重来源**  
   - 官网提供了两种模型权重：**训练** 和 **推理**。  
   - 请务必下载并使用 **训练用权重**（前缀为 `savanna_` 的模型权重）。  

   ![](./image//evo2_model.png)

2. **`--model-size` 参数说明**  
   - 对于 7B 和 40B 的模型，需注意 `--model-size` 参数取值：  

   | 参数值               | 对应模型              |
   |----------------------|----------------------|
   | `7b`                 | `savanna_evo2_7b_base` |
   | `7b_arc_longcontext` | `savanna_evo2_7b`      |
   | `40b`                | `savanna_evo2_40b_base`|
   | `40b_arc_longcontext`| `savanna_evo2_40b`     |

**训练**

`onescience/examples/biosciences/evo2/checkpoint` 和 `onescience/examples/biosciences/evo2/data`分别用于存放模型与数据，可以通过软链接的方式将目标路径指向这里。

**单节点多卡训练**

1. 需要加载dtk相关环境(以508为例)：
    ```bash
    module load sghpc-mpi-gcc
    ```
2. 运行脚本进行训练或微调
    ```bash
    # 从零训练只需注释掉 ckpt-dir 参数即可
    sh train_single_node_evo2_7b.sh
    ```
3. 重要参数说明
- 必要参数：训练脚本 `train_one_node.py`
- 必要参数：数据配置文件`the path of your data config`,具体格式可以参考config文件夹下示例
- dataset-dir：数据存放地址，和data config保持一致
- model-size：模型类型，可选有`1b,1b_nv,40b,40b_arc_longcontext,40b_nv,7b,7b_arc_longcontext,7b_nv,test,test_nv`
- devices：用到显卡数量
- ckpt-dir：预加载模型地址

```shell
python  $PROJECT_ROOT/examples/biosciences/evo2/train_one_node.py\
    -d $PROJECT_ROOT/examples/biosciences/evo2/config/genome_data_config.yaml\
    --dataset-dir $PROJECT_ROOT/examples/biosciences/evo2/data/genome_data\
    --model-size 7b_arc_longcontext\
    --devices 4 \
    --num-nodes 1 \
    --seq-length 8192 \
    --micro-batch-size 2 \
    --lr 0.0001 \
    --warmup-steps 5 \
    --max-steps 1000 \
    --clip-grad 1 \
    --wd 0.01 \
    --activation-checkpoint-recompute-num-layers 1 \
    --val-check-interval 50 \
    --ckpt-async-save\
    # --ckpt-dir .model \
```

**多节点多卡训练**

多节点多卡主要涉及sbatch配置文件`train_multi_node_slurm_evo2.sh`和执行文件`train_evo2.sh`：
```shell
train_multi_node_slurm_evo2.sh

#!/bin/bash
#SBATCH -J evo2_for_onescience # 集群项目名字
#SBATCH -p k100ai # 申请显卡型号
#SBATCH --nodes=4 # 使用节点个数
#SBATCH --ntasks-per-node=4 
#SBATCH --cpus-per-task=4
#SBATCH --gres=dcu:4 # 单节点使用显卡数
#SBATCH -o evo2/logs%j.out     # log地址，如需要二级目标，需要先手动建立文件夹 

# 508集群激活相关环境
module load sghpc-mpi-gcc
conda activate test-evo2env
unset ROCBLAS_TENSILE_LIBPATH 

DEVICES=${SLURM_GPUS_PER_NODE:-4}
echo "SLURM_JOB_NUM_NODES: $SLURM_JOB_NUM_NODES"
echo "SLURM_NTASKS_PER_NODE: $SLURM_NTASKS_PER_NODE" 

export NCCL_IB_HCA=mlx5_0
export NCCL_SOCKET_IFNAME=ib0
export HSA_FORCE_FINE_GRAIN_PCIE=1
export OMP_NUM_THREADS=1
export HIP_VISIBLE_DEVICES=0,1,2,3 # 单节点卡数
export CUDA_DEVICE_MAX_CONNECTIONS=1

nodes=$(scontrol show hostnames $SLURM_JOB_NODELIST)
nodes_array=($nodes)

# 第一个节点的地址
master_addr=${nodes_array[0]}

# 主节点的端口（可以根据需要调整）
master_port=29500

# 在每个节点上启动 torchrun
echo SLURM_NNODES=$SLURM_NNODES
echo master_addr=$master_addr
echo master_port=$master_port

srun train_evo2.sh

```
```shell
train_evo2.sh 相关参数含义参考单节点

#!/bin/bash

MODEL_SIZE=1b
CP_SIZE=1
TP_SIZE=1
PP_SIZE=1
MICRO_BATCH_SIZE=2
GRAD_ACC_BATCHES=1
SEQ_LEN=512
MAX_STEPS=100
VAL_CHECK=50
CLIP_GRAD=250 # 梯度剪裁
EXTRA_ARGS="--enable-preemption --use-megatron-comm-overlap-llama3-8k --ckpt-async-save --overlap-grad-reduce --clip-grad $CLIP_GRAD --eod-pad-in-loss-mask"
EXTRA_ARG_DESC="BF16_perf_cg250_continue"
LR=0.0003
MIN_LR=0.00003
WU_STEPS=2500
# 0xDEADBEEF
SEED=1234
WD=0.1
ADO=0.01
HDO=0.01

# DEVICES=${SLURM_GPUS_PER_NODE:-4}
# echo "SLURM_JOB_NUM_NODES: $SLURM_JOB_NUM_NODES"
# echo "SLURM_NTASKS_PER_NODE: $SLURM_NTASKS_PER_NODE" 

PROJECT_ROOT=$(python -c "from pathlib import Path; print(Path(__name__).resolve().parents[5])")

echo "ONESCIENCE_PATH:" $PROJECT_ROOT

cd $PROJECT_ROOT/examples/biosciences/evo2/checkpoint/evo2-7b

DIRS=(
    "./lightning_logs"
    "./results"
)

for DIR in "${DIRS[@]}"; do
    if [ -d "$DIR" ]; then
        echo "Del Files: $DIR"
        rm -rf "$DIR"
    else
        echo "Files Not Exist: $DIR"
    fi
done

python $PROJECT_ROOT/examples/biosciences/evo2/train_slurm.py\
    -d $PROJECT_ROOT/examples/biosciences/evo2/config/training_data_config.yaml\
    --dataset-dir $PROJECT_ROOT/examples/biosciences/evo2/data/data_evo2_612\
    --model-size 7b_arc_longcontext \
    --devices 4 \
    --num-nodes 4 \
    --seq-length 1024 \
    --micro-batch-size 4 \
    --lr 0.0001 \
    --warmup-steps 5 \
    --max-steps 1000 \
    --clip-grad 1 \
    --wd 0.01 \
    --activation-checkpoint-recompute-num-layers 1 \
    --val-check-interval 50 \
    --ckpt-async-save\
    # --num-nodes=${SLURM_JOB_NUM_NODES} \
    # --devices=${DEVICES} \
    # --grad-acc-batches $GRAD_ACC_BATCHES \
    # --max-steps=$MAX_STEPS \
    # --seed $SEED \
    # ${EXTRA_ARGS} \
    # --lr $LR \
    # --wd $WD \
    # --min-lr $MIN_LR \
    # --warmup-steps $WU_STEPS \
    # --attention-dropout $ADO \
    # --hidden-dropout $HDO \
    # --limit-val-batches=20 \
    # --val-check-interval=${VAL_CHECK} \
    # --seq-length=${SEQ_LEN} \
    # --tensor-parallel-size=${TP_SIZE} \
    # --context-parallel-size=${CP_SIZE} \
    # --pipeline-model-parallel-size=${PP_SIZE} \
    # --micro-batch-size=${MICRO_BATCH_SIZE} \
    # --model-size=${MODEL_SIZE} \
    # --workers 10

```

**推理**

在获得预训练或微调后的 **Evo2 checkpoint** 后，可以使用如下命令让模型根据提示生成 DNA 序列：
```bash
python infer.py --help 
```
**命令行参数说明**

```text
usage: infer_evo2 [-h] [--prompt PROMPT] --ckpt-dir CKPT_DIR
                  [--temperature TEMPERATURE] [--top-k TOP_K] [--top-p TOP_P]
                  [--max-new-tokens MAX_NEW_TOKENS]
                  [--tensor-parallel-size TENSOR_PARALLEL_SIZE]
                  [--pipeline-model-parallel-size PIPELINE_MODEL_PARALLEL_SIZE]
                  [--context-parallel-size CONTEXT_PARALLEL_SIZE]
                  [--output-file OUTPUT_FILE]
options:
  -h, --help            显示帮助信息并退出。
  --prompt PROMPT       用于生成序列的提示词。默认是大肠杆菌 (E. coli) 的系统发育分类标签。
  --ckpt-dir CKPT_DIR   指向包含预训练 Evo2 模型的 NeMo2 checkpoint 目录。（必填）
  --temperature TEMPERATURE
  --top-k TOP_K         
  --top-p TOP_P         
  --max-new-tokens MAX_NEW_TOKENS    生成的最大新 token 数。                   
  --tensor-parallel-size TENSOR_PARALLEL_SIZE    张量并行大小，默认值为 1。
  --pipeline-model-parallel-size PIPELINE_MODEL_PARALLEL_SIZE    流水线并行大小，默认值为 1。         
  --context-parallel-size CONTEXT_PARALLEL_SIZE    上下文并行大小，默认值为 1。
  --output-file OUTPUT_FILE    生成序列的输出文件。如果未指定，输出将直接打印在终端。                   
```
**使用示例**
```bash
# 最简单的调用方式
srun python infer.py  --ckpt-dir checkpoint/evo2_nemo_7b --prompt "ATGCGT"
# 将输出结果保存为 .txt 文件
srun python infer.py  --ckpt-dir checkpoint/evo2_nemo_7b --prompt "ATGCGT" --output-file result.txt
```
**注意**   
--ckpt-dir 加载的 checkpoint 需要是 evo2 的 NeMo2 类型的checkpoint。

**在超算互联网使用**

**许可证**

evo2项目（包括代码和模型参数）在[Apache 2.0](https://github.com/ArcInstitute/evo2/LICENSE)许可下提供，可免费用于学术研究和商业用途。

## 工业仿真

### 流体力学（AI for CFD）

#### CFD_Benchmark 

模型简介 ****

CFD_Benchmark 是一个面向深度学习研究者的开源库，特别适用于神经偏微分方程（PDE）求解器。该库基于清华大学开源的 GitHub 项目 [Neural-Solver-Library](https://github.com/thuml/Neural-Solver-Library/) 进行了扩展，支持DDP并行，加入了新的模型和数据集。

本库目前支持以下基准测试,且未来：

- 来自 [[FNO]](https://arxiv.org/abs/2010.08895) 和 [[geo-FNO]](https://arxiv.org/abs/2207.05209) 的六个标准基准
- PDEBench [[NeurIPS 2022 Track 数据集与基准]](https://arxiv.org/abs/2210.07182)，用于自回归任务的基准测试
- ShapeNet-Car 数据集 [[TOG 2018]](https://dl.acm.org/doi/abs/10.1145/3197517.3201325)，用于工业设计任务的基准测试
- BubbleML 数据集[[Multiphase Multiphysics Dataset]](https://arxiv.org/abs/2307.14623),用于研究多物理相变现象

**模型结构**

以下是支持的神经 PDE 求解器列表：


- **Transolver** - Transolver: A Fast Transformer Solver for PDEs on General Geometries [[ICML 2024]](https://arxiv.org/abs/2402.02366) [[Code]](https://github.com/thuml/Neural-Solver-Library/blob/main/models/Transolver.py)
- **ONO** - Improved Operator Learning by Orthogonal Attention [[ICML 2024]](https://arxiv.org/abs/2310.12487v3) [[Code]](https://github.com/thuml/Neural-Solver-Library/blob/main/models/ONO.py)
- **Factformer** - Scalable Transformer for PDE Surrogate Modeling [[NeurIPS 2023]](https://arxiv.org/abs/2305.17560) [[Code]](https://github.com/thuml/Neural-Solver-Library/blob/main/models/Factformer.py)
- **U-NO** - U-NO: U-shaped Neural Operators [[TMLR 2023]](https://openreview.net/pdf?id=j3oQF9coJd) [[Code]](https://github.com/thuml/Neural-Solver-Library/blob/main/models/U_NO.py)
- **LSM** - Solving High-Dimensional PDEs with Latent Spectral Models [[ICML 2023]](https://arxiv.org/pdf/2301.12664) [[Code]](https://github.com/thuml/Neural-Solver-Library/blob/main/models/LSM.py)
- **GNOT** - GNOT: A General Neural Operator Transformer for Operator Learning [[ICML 2023]](https://arxiv.org/abs/2302.14376) [[Code]](https://github.com/thuml/Neural-Solver-Library/blob/main/models/GNOT.py)
- **F-FNO** - Factorized Fourier Neural Operators [[ICLR 2023]](https://arxiv.org/abs/2111.13802) [[Code]](https://github.com/thuml/Neural-Solver-Library/blob/main/models/F_FNO.py)
- **U-FNO** - An enhanced Fourier neural operator-based deep-learning model for multiphase flow [[Advances in Water Resources 2022]](https://www.sciencedirect.com/science/article/pii/S0309170822000562) [[Code]](https://github.com/thuml/Neural-Solver-Library/blob/main/models/U_FNO.py)
- **Galerkin Transformer** - Choose a Transformer: Fourier or Galerkin [[NeurIPS 2021]](https://arxiv.org/abs/2105.14995) [[Code]](https://github.com/thuml/Neural-Solver-Library/blob/main/models/Galerkin_Transformer.py)
- **MWT** - Multiwavelet-based Operator Learning for Differential Equations [[NeurIPS 2021]](https://openreview.net/forum?id=LZDiWaC9CGL) [[Code]](https://github.com/thuml/Neural-Solver-Library/blob/main/models/MWT.py)
- **FNO** - Fourier Neural Operator for Parametric Partial Differential Equations [[ICLR 2021]](https://arxiv.org/pdf/2010.08895) [[Code]](https://github.com/thuml/Neural-Solver-Library/blob/main/models/FNO.py)
- **Transformer** - Attention Is All You Need [[NeurIPS 2017]](https://arxiv.org/pdf/1706.03762) [[Code]](https://github.com/thuml/Neural-Solver-Library/blob/main/models/Transformer.py)

- **GFNO** - Group Equivariant Fourier Neural Operators for Partial Differential Equations[[2023 Poster]](https://arxiv.org/pdf/1706.03762)[[Code]](https://github.com/divelab/AIRS/blob/main/OpenPDE/G-FNO/models/GFNO.py)

部分视觉网络也可作为结构化几何任务的良好基线：

- **Swin Transformer** - Swin Transformer: Hierarchical Vision Transformer using Shifted Windows [[ICCV 2021]](https://arxiv.org/abs/2103.14030) [[Code]](https://github.com/thuml/Neural-Solver-Library/blob/main/models/Swin_Transformer.py)
- **U-Net** - U-Net: Convolutional Networks for Biomedical Image Segmentation [[MICCAI 2015]](https://arxiv.org/pdf/1505.04597) [[Code]](https://github.com/thuml/Neural-Solver-Library/blob/main/models/U_Net.py)

一些经典几何深度模型也被包含用于设计任务：

- **Graph-UNet** - Graph U-Nets [[ICML 2019]](https://arxiv.org/pdf/1905.05178) [[Code]](https://github.com/thuml/Neural-Solver-Library/blob/main/models/Graph_UNet.py)
- **GraphSAGE** - Inductive Representation Learning on Large Graphs [[NeurIPS 2017]](https://arxiv.org/pdf/1706.02216) [[Code]](https://github.com/thuml/Neural-Solver-Library/blob/main/models/GraphSAGE.py)
- **PointNet** - PointNet: Deep Learning on Point Sets for 3D Classification and Segmentation [[CVPR 2017]](https://arxiv.org/pdf/1612.00593) [[Code]](https://github.com/thuml/Neural-Solver-Library/blob/main/models/PointNet.py)

还包含图神经网络：

- **MeshGraphNet** LEARNING MESH-BASED SIMULATION WITH GRAPH NETWORKS[ICLR 2021](https://arxiv.org/abs/2010.03409) [[Code]](https://github.com/google-deepmind/deepmind-research/tree/master/meshgraphnets)

**数据集准备**

请参考对应基准测试下的数据集下载链接，下载所需数据集。

**训练**

**单卡训练**

训练和评估模型。我们在 `./scripts/` 文件夹下提供了所有基准的实验脚本。你可以通过如下命令复现实验结果：

```bash
bash ./scripts/StandardBench/airfoil/Transolver.sh
```

运行`python run.py -h`可以查看各参数作用

**多卡训练**

可以在`./scripts/` 文件夹下的脚本中加入mpirun 的方式实现多卡训练

```bash
mpirun -np <num_GPUs> --allow-run-as-root python run.py ...
```

若在 Docker 容器内运行，多GPU命令可能需加 `--allow-run-as-root`。

torchrun启动多节点多卡训练：

```bash
torchrun --standalone --nnodes=<num_nodes> --nproc_per_node=<num_GPUs> run.py ...
```

如果在支持slurm作业调度系统的环境下进行跨节点并行训练，根据实际需求更改slurm脚本，可以执行如下脚本：

```bash
sbatch slurm.sh
```

**推理**

将脚本中的`--eval`参数设置为1即可

许可证 ****

CFD_Benchmark 项目（包括代码和模型参数）在[Apache 2.0](https://github.com/thuml/Neural-Solver-Library/blob/main/LICENSE)许可下提供，可免费用于学术研究和商业用途。

#### DeepCFD 

**模型简介**

通过数值求解纳维-斯托克斯方程的计算流体动力学（CFD）仿真，在工程应用领域中是一个必不可少的工具。然而，对于实际流体问题，例如在气动外形优化中，CFD程序所需的计算成本和内存需求会变得非常高。这一高昂的成本与流体流动控制方程的复杂性相关联，其中包括难以解决的非线性偏微分项，这导致了长时间的计算，限制了设计方案迭代速度。

该模型参照 [DeepCFD](https://arxiv.org/abs/2004.08826) 的代码构建，基于卷积神经网络（CNN）模型，它能有效地为非均匀稳定层流的问题提供近似解。它能够直接从用最先进CFD代码生成的真实数据中学习纳维-斯托克斯方程的完整解，包括速度场和压力场。使用DeepCFD，在低误差率的情况下，相比传统CFD方法，速度提高了最多三个数量级。

**模型结构**

该项目中包括单解码器和多解码器的 “AutoEncoder” 及 “UNet” 架构，具体细节可参考[原论文](https://arxiv.org/abs/2004.08826)。

**数据集准备**

此项目的数据集可以使用以此链接[下载](https://zenodo.org/record/3666056/files/DeepCFD.zip?download=1)。该文件夹包含文件 dataX 和 dataY，其中第一个文件提供了981个管道流样本的几何输入信息，而dataY文件则提供了这些样本的真实CFD解，包括使用simpleFOAM求解器得到的速度（Ux和Uy）场和压力（p）场。图1详细描述了每个文件的结构。

该数据集中的数据使用 OpenFOAM 求得。数据集有两个文件 dataX 和 dataY。dataX 包含 981 个通道流样本几何形状的输入信息，dataY 包含对应的 OpenFOAM 求解结果。dataX 和 dataY 都具有相同的维度（Ns，Nc，Nx，Ny），其中第一轴是样本数（Ns），第二轴是通道数（Nc），第三和第四轴分别是 x 和 y 中的元素数量（Nx 和 Ny）。在输入数据 dataX 中，第一通道是计算域中障碍物的SDF（Signed distance function），第二通道是流动区域的标签，第三通道是计算域边界的 SDF。在输出数据 dataY 中，第一个通道是水平速度分量（Ux），第二个通道是垂直速度分量（Uy），第三个通道是流体压强（p）。

<p align="center">
<img src="./image/DeepCFD_DataStruct.png" height = "400" alt="" align=center />
<br><br>
<b></b> DeepCFD 数据集结构
</p>


用户也可以添加自己的数据集用于训练和推理。

**训练**

**单卡训练**

```shell
python3 deepcfd.py [OPTIONS]
Options:
    -d, --device        TEXT  device: 'cpu', 'cuda', 'cuda:0' (default: cuda if available)
    -n, --net           TEXT  network architecture: UNetEx or AutoEncoder (default: UNetEx)
    -mi, --mmodel-input PATH  input dataset with sdf1,flow-region and sdf2 fields (default: dataX.pkl)
    -mo, --model-output PATH  output dataset with Ux,Uy and p (default: dataY.pkl)
    -o, --output        PATH  model output (default: mymodel.pt)
    -k, --kernel-size   INT   kernel size (default: 5)
    -f, --filters       TEXT  filter size (default: 8,16,32,32)
    -l, --learning-rate FLOAT learning rage (default: 0.001)
    -e, --epochs        INT   number of epochs (default: 1000)
    -b, --batch-size    INT   training batch size (default: 32)
    -p, --patience      INT   number of epochs for early stopping (default: 300)
    -v, --visualize           flag for visualizing ground-truth vs prediction plots (default: False)
```

**多卡训练**

```shell
mpirun -np <num_GPUs> --allow-run-as-root python deepcfd.py
```

若在 Docker 容器内运行，多GPU命令可能需加 `--allow-run-as-root`。

torchrun启动多节点多卡训练：

```shell
torchrun --standalone --nnodes=<num_nodes> --nproc_per_node=<num_GPUs> main.py
```

如果在支持slurm作业调度系统的环境下进行跨节点并行训练，可以执行如下脚本：

```shell
sbatch slurm.sh
```

**推理**

```shell
python inference.py
```

**超算互联网使用**

商品地址：[商品详情](https://www.scnet.cn/ui/mall/detail/goods?type=software&common1=MODEL&id=1869646180991709186&resource=MODEL&keyword=deepcfd)

**许可证** 

DeepCFD 项目（包括代码和模型参数）在[Apache 2.0](https://github.com/mdribeiro/DeepCFD/blob/master/LICENSE)许可下提供，可免费用于学术研究和商业用途。



#### Vortex_shedding_MGN

**模型简介** 

该示例是 [DeepMind](https://github.com/deepmind/deepmind-research/tree/master/meshgraphnets) 涡街示例的 PyTorch 版本重实现。演示了如何训练图神经网络（GNN）以评估参数化几何上的瞬态涡街。

MeshGraphNets 是一种用于处理网格数据的图神经网络（GNN）架构，特别适用于模拟物理系统中的复杂相互作用。MeshGraphNets 结合了图神经网络的强大表示能力和物理模拟的精确性，能够高效地模拟和预测复杂的物理现象。

**模型结构** 

该模型是自回归的。首先通过图神经网络将图状态编码为潜在向量。然后，多头时序模型将初始条件的token和物理参数作为输入，在潜在空间中预测后续时间序列的解，类似语言模型的方式。

模型使用输入网格为每个样本构造一个双向的 DGL 图。  
节点特征包含（共3个）：

- 时间步 $t$ 的速度分量，即 $u_t$, $v_t$  
- 时间步 $t$ 的压力，$p_t$

每个样本的边特征是时间无关的，包含（共3个）：

- 边两端节点之间的相对 $x$ 和 $y$ 距离  
- 相对距离向量的 L2 范数

模型的输出是未来时间步的速度分量，即 $[\ldots, (u_{t}$, $v_{t}), (u_{t+1}$, $v_{t+1}), \ldots]$，以及压力 $[\ldots,p_{t},p_{t+1}\,\ldots]$。

对于 PbGMR-GMUS，编码器和解码器的隐藏维度均设为128，且均由两层隐藏层组成。编码-解码过程每个 GPU 的批量大小设为1。处理器中使用均值聚合进行消息传递。学习率为0.0001，按指数衰减，衰减率为0.9999991。训练轮数为300。

多头注意力时间模型中，每个令牌的维度为 $3 \times 256 = 768$，时间模型的隐藏维度为 $4 \times 768 = 3072$，头数为 8。用于序列模型训练的每个 GPU 批次大小为 10。训练轮数设置为 200000。

**数据集准备** 

本示例使用涡街数据集。数据集包含 51 个训练样本和 50 个测试样本，这些样本均使用 OpenFOAM 在不规则的二维三角网格上模拟得到，每个样本包含 401 个时间步，时间步长为 0.5 秒。样本中的雷诺数各不相同。每个样本共享相同的网格，节点数为 1699。可以通过执行以下命令从DeepMind的仓库下载数据：

```shell
cd raw_dataset
sh download_dataset.sh cylinder_flow
```

**训练** 

需要额外安装dgl依赖包，请执行以下命令：

```shell
pip install http://112.11.119.99:18000/debug/dgl/dtk25.04-rc5/dgl-2.2.1%2Bdas.opt1.dtk2504-cp310-cp310-manylinux_2_28_x86_64.whl
```

非DCU环境请执行以下命令安装dgl依赖包

```shell
pip install dgl
```

此示例要求tensorflow库加载.tfrecord中的数据格式。安装时使用

```shell
pip install tensorflow
```

**单卡训练**

```shell
python train.py
```

**多卡训练**

```shell
mpirun -np <num_GPUs> python train.py
```

若在 Docker 容器内运行，多GPU命令可能需加 `--allow-run-as-root`。

torchrun启动多节点多卡训练：

```shell
torchrun --standalone --nnodes=<num_nodes> --nproc_per_node=<num_GPUs> train.py
```

如果在支持slurm作业调度系统的环境下进行跨节点并行训练，可以执行如下脚本：

```shell
sbatch slurm.sh
```

**推理**

```shell
python inference.py
```

这将以 `.gif` 格式保存测试数据集的预测结果，文件存放在 `animations` 目录下。

**超算互联网使用**

商品地址：[商品详情](https://www.scnet.cn/ui/mall/detail/goods?type=software&common1=MODEL&id=1848650507239088129&resource=MODEL&keyword=meshgraphnet)

**许可证** 

Vortex_shedding_MGN 项目（包括代码和模型参数）在[Apache 2.0](https://github.com/google-deepmind/deepmind-research/blob/master/LICENSE)许可下提供，可免费用于学术研究和商业用途。


#### Lagrangian_MGN

**模型简介** 

这是一个基于粒子模拟的MeshGraphNet示例，基于[Learning to Simulate](https://sites.google.com/view/learning-to-simulate/)工作。它演示了如何使用图神经网络（GNN）模拟拉格朗日流体、固体和可变形材料。

在本项目中，我们提供了一个基于拉格朗日网格的流体仿真示例。拉格朗日网格采用基于粒子的方法，其中顶点代表流体粒子，边则表示它们之间的相互作用。与欧拉网格（网格固定不变）相比，拉格朗日网格更加灵活，因为它不需要对领域进行网格划分或与边界对齐。

因此，拉格朗日网格非常适合表示复杂的几何形状和自由边界问题，例如水花飞溅和物体碰撞。然而，拉格朗日仿真的一个缺点是通常需要设置更小的时间步长，以保持物理预测的有效性。

**模型结构** 

该模型使用 MeshGraphNet 来捕捉流体系统的动力学。系统被表示为一个图结构，图中的顶点对应流体粒子，边表示粒子之间的相互作用。该模型为自回归模型，利用历史数据预测未来状态。顶点的输入特征包括当前位置、速度、节点类型（如流体、沙子、边界）以及历史速度。模型的输出是加速度，即当前速度与下一速度之差。速度和加速度均由位置序列导出，并归一化为标准高斯分布以保持一致性。

为了计算效率，针对方形或立方域，我们不显式构建壁面节点，而是给每个内部粒子节点分配一个壁面特征，表示其与域边界的距离。对于系统维度为 d=2 或 d=3 的情况，特征按如下结构组织：

- **节点特征**:
  - 位置（维度为d）
  - 历史速度（维度为 t×d），其中时间步数 t 可通过配置参数 data.num_history 设置
  - 节点类型的独热编码（例如6种类型）
  - 壁面特征（维度为 2×d）
- **边特征**：位移（维度为d）、距离（维度为1）
- **节点目标**：加速度（维度为d）

我们根据预设的半径构建边，当两个粒子节点之间的距离小于该半径时建立连接。训练过程中，我们对时间序列进行打乱，并以批次形式训练，图结构在数据加载器中动态构建。推理时，预测结果通过迭代方式展开，并基于先前的预测动态构建新的图结构。壁面特征在此过程中在线计算。为了增强模型的鲁棒性，训练时会添加少量噪声。

模型的编码器、处理器和解码器的隐藏维度均为128。编码器和解码器各包含两层隐藏层，处理器由十层消息传递层组成。以Water数据集为例，每个GPU使用的批量大小为20，处理器中的消息传递采用求和聚合方式。学习率设置为0.0001，并采用余弦退火调度进行衰减。这些超参数可通过命令行或配置文件进行调整。

**数据集准备** 

对于这个例子，我们使用[DeepMind的粒子物理数据集](https://sites.google.com/view/learning-to-simulate).其中一些数据集包含基于粒子的流体飞溅和反弹模拟在盒子或立方体内，而其他则使用沙子或粘稠物等材料。总共有17个数据集，其中一些如下：

| Datasets  | Num Particles | Num Time Steps | dt    | Ground Truth Simulator |
| --------- | ------------- | -------------- | ----- | ---------------------- |
| Water-3D  | 14k           | 800            | 5ms   | SPH                    |
| Water     | 2k            | 1000           | 2.5ms | MPM                    |
| WaterRamp | 2.5k          | 600            | 2.5ms | MPM                    |
| Sand      | 2k            | 320            | 2.5ms | MPM                    |
| Goop      | 1.9k          | 400            | 2.5ms | MPM                    |

请参阅[原始论文]中的**B.1**节(https://arxiv.org/abs/2002.09405).

要从DeepMind的仓库下载数据，请运行：

```shell
cd raw_dataset
bash download_dataset.sh Water ./data/
```

其中，`Water`为数据集名称，  `./data/`为数据存储的目录

**训练** 

需要额外安装dgl依赖包，请执行以下命令：

```shell
pip install http://112.11.119.99:18000/debug/dgl/dtk25.04-rc5/dgl-2.2.1%2Bdas.opt1.dtk2504-cp310-cp310-manylinux_2_28_x86_64.whl
```

非DCU环境请执行以下命令安装dgl依赖包

```shell
pip install dgl
```

此示例需要使用`tensorflow`库加载`.tfrecord`格式的数据集，所以需要下载额外的tensorflow库

```shell
pip install "tensorflow<=2.17.1"
```

此示例使用[Hydra](https://hydra.cc/docs/intro/)用于[实验](https://hydra.cc/docs/patterns/configuring_experiments/)配置。Hydra提供了一种方便的方法来修改几乎任何实验参数，例如数据集设置、模型配置和优化器选项，通过命令行或配置文件。

要查看完整脚本选项，请运行以下命令：

```shell
python train.py --help
```

如果遇到 Hydra 配置问题，可能会收到不太有帮助的错误信息。此时，可以设置环境变量 `HYDRA_FULL_ERROR=1`，以获取更详细的错误信息：

```shell
HYDRA_FULL_ERROR=1 python train.py ...
```

**单卡训练**

以使用Water数据集训练模型为例，请运行：

```shell
python train.py +experiment=water data.data_dir=./data/Water resume_dir=./model/Water
```

**多卡训练**

```shell
mpirun -np <num_GPUs> --allow-run-as-root python train.py ...
```

若在 Docker 容器内运行，多GPU命令可能需加 `--allow-run-as-root`

torchrun启动多节点多卡训练：

```shell
torchrun --standalone --nnodes=<num_nodes> --nproc_per_node=<num_GPUs> train.py  ...
```

如果在支持slurm作业调度系统的环境下进行跨节点并行训练，可以执行如下脚本：

```shell
sbatch slurm.sh
```

**推理**

推理脚本 `inference.py` 也支持 Hydra 配置，确保训练和推理过程的一致性。

模型训练完成后，运行以下命令：

```shell
python inference.py +experiment=water \
    data.data_dir=./data/Water \
    data.test.num_sequences=4 \
    resume_dir=./model/water \
    output=./result/water/inference
```

使用 `resume_dir` 参数指定模型检查点的位置。这会将测试数据集的预测结果保存为动画 `.gif` 文件，存放在 `./result/water/inference/animations` 目录下。

脚本还会生成一个 `error.png` 文件，用于展示展开误差的可视化。结果可能类似于以下之一：

<p align="center">
<img src="./image/lagrangian_meshgraphnet_multi.png" height = "350" alt="" align=center />
<br><br>
<b></b> 预测结果可视化
</p>


**许可证** 

Lagrangian_MGN 项目（包括代码和模型参数）在[Apache 2.0](https://github.com/google-deepmind/deepmind-research/blob/master/LICENSE)许可下提供，可免费用于学术研究和商业用途。

#### Transolver-Car-Design

**模型简介** 

这是一个用于预测汽车设计任务的模型，它用于预测驾驶汽车周围的风速和表面压力，以此来计算风阻系数。模型参照[Transolver](https://arxiv.org/abs/2402.02366) 中的开源模型代码进行构建。

<p align="center">
<img src="./image/car_task.png" height = "250" alt="" align=center />
<br><br>
<b></b> 汽车设计任务
</p>


**模型结构** 

Transolver是一种基于物理感知令牌的Transformer PDE求解器，通过将网格点自适应划分为物理相关的切片，实现令牌级别的物理注意力计算，显著降低计算复杂度并提升几何泛化能力。其核心特点包括线性复杂度的高效注意力机制、对非结构化网格的天然适应性，以及在复杂物理场景和分布外条件下的强泛化性能。

**数据集准备** 

原始数据可以此处[[下载]](http://www.nobuyuki-umetani.com/publication/mlcfd_data.zip)，由[Nobuyuki Umetani](https://dl.acm.org/doi/abs/10.1145/3197517.3201325)提供。

**训练** 

1. 需要额外安装torch_cluster依赖包，请执行以下命令：

```shell
pip install http://112.11.119.99:18000/debug/fastpt/das1.5/torch_cluster-1.6.3-cp310-cp310-manylinux_2_28_x86_64.whl
```

​	非DCU环境请执行以下命令安装torch_cluster依赖包

```shell
pip install torch_cluster
```

2. 训练和评估模型

参数说明

| 参数名                    | 类型  | 默认值                                   | 作用说明                                                |
| ------------------------- | ----- | ---------------------------------------- | ------------------------------------------------------- |
| `--data_dir`              | str   | `./dataset/mlcfd_data/training_data`     | 训练数据所在目录路径，包含所有原始CFD数据文件。         |
| `--preprocessed_save_dir` | str   | `./dataset/mlcfd_data/preprocessed_data` | 预处理数据保存目录，用于存储处理后的训练/验证数据。     |
| `--model_save_dir`        | str   | `./metrics`                              | 训练后的模型保存目录。                                  |
| `--fold_id`               | int   | 0                                        | 选择哪个param子文件夹作为测试/验证集。                  |
| `--gpu`                   | int   | 0                                        | 指定使用的GPU编号，默认为0，若无GPU则使用CPU。          |
| `--val_iter`              | int   | 10                                       | 验证时每隔多少个训练迭代执行一次模型验证。              |
| `--cfd_config_dir`        | str   | `cfd/cfd_params.yaml`                    | CFD仿真参数配置文件路径。                               |
| `--cfd_model`             | str   | `Transolver`                             | 选择的CFD模型名称。                                     |
| `--cfd_mesh`              | bool  | False                                    | 是否使用CFD网格信息，启用后会使用网格相关特征。         |
| `--r`                     | float | 0.2                                      | 影响图神经网络邻域范围的半径参数。                      |
| `--weight`                | float | 0.5                                      | 压力项损失的权重比例，默认0.5。                         |
| `--lr`                    | float | 0.001                                    | 模型训练时初始的学习率。                                |
| `--batch_size`            | int   | 1                                        | 训练或验证时的批大小。                                  |
| `--nb_epochs`             | int   | 200                                      | 总训练轮数。                                            |
| `--preprocessed`          | int   | 1                                        | 是否使用预处理数据，1为使用，0为不使用。                |
| `--result_dir`            | str   | `./results`                              | 推理结果保存的根目录，包括npy、vtk、vis等子目录。       |
| `--save_vtk`              | bool  | False                                    | 是否保存推理预测结果为VTK文件，便于后续可视化。         |
| `--visualize`             | bool  | False                                    | 是否基于VTK文件生成可视化图片，需配合`--save_vtk`使用。 |


我们在文件夹`./scripts/`提供了运行的脚本，脚本中默认为单卡执行。您可以使用以下命令执行:

**单卡训练**

```shell
bash scripts/Transolver.sh # for Training 
bash scripts/Evaluation.sh # for Evaluation
```

**多卡训练**

```shell
mpirun -np <num_GPUs> --allow-run-as-root python main.py
```

若在 Docker 容器内运行，多GPU命令可能需加 `--allow-run-as-root`

torchrun启动多节点多卡训练：

```shell
torchrun --standalone --nnodes=<num_nodes> --nproc_per_node=<num_GPUs> main.py
```

如果在支持slurm作业调度系统的环境下进行跨节点并行训练，可以执行如下脚本：

```shell
sbatch slurm.sh
```

注意: 您需要将参数 `--data_dir `和 `--preprocessed_save_dir `更改为数据集路径。这里的`data_dir`用于原始数据，`preprocessed_save_dir`则用于保存预处理后的数据。

如果您已经下载或生成了预处理的数据，可以将`--preprocessed`更改为True以加快速度，不使用`--preprocessed`时默认为true。

在推理时，加入`--save_vtk`选项可以将模型预测的结果保存为vtk文件（保存在results文件夹内），即可paraview中进行可视化。

加入`--visualize`选项可以直接将模型预测的结果直接进行可视化展示，不过生成的图片为静态的，不能转换视角，这里更建议使用paraview。`--visualize`选项需与`--save_vtk`选项搭配使用。

3.您也可以选择添加自己的模型。以下是说明：

-在文件夹`./models/`下添加模型文件。

-将模型配置添加到`./main.py`中。

-在文件夹 `./scripts/`下添加脚本文件，并更改参数--model。

**许可证** 

Transolver-Car-Design 项目（包括代码和模型参数）在[Apache 2.0](https://github.com/thuml/Transolver/blob/main/LICENSE)许可下提供，可免费用于学术研究和商业用途。


#### Transolver-Airfoil-Design

**模型简介** 

这是一个用于翼型设计的模型，它用于在不同雷诺数和攻角条件下，估计二维翼型周围及表面的物理量。模型参照[Transolver](https://arxiv.org/abs/2402.02366) 中的开源模型代码进行构建。


<p align="center">
<img src="./image/airfoil_task.png" height = "220" alt="" align=center />
<br><br>
<b></b> 翼型设计任务
</p>


**模型结构** 

Transolver是一种基于物理感知令牌的Transformer PDE求解器，通过将网格点自适应划分为物理相关的切片，实现令牌级别的物理注意力计算，显著降低计算复杂度并提升几何泛化能力。其核心特点包括线性复杂度的高效注意力机制、对非结构化网格的天然适应性，以及在复杂物理场景和分布外条件下的强泛化性能。

**数据集准备** 

实验数据由[AirfRANS](https://github.com/Extrality/AirfRANS)提供。您可以通过此[链接](https://data.isir.upmc.fr/extrality/NeurIPS_2022/Dataset.zip)直接下载（9.3GB），可以通过此通过此[链接](https://airfrans.readthedocs.io/en/latest/notes/introduction.html)查看数据集的一些描述。

**训练** 

1. 需要额外安装torch_cluster依赖包，请执行以下命令：

```
pip install http://112.11.119.99:18000/debug/fastpt/das1.5/torch_cluster-1.6.3-cp310-cp310-manylinux_2_28_x86_64.whl
pip install seaborn
```

2. 训练

参数说明

| 参数名          | 类型  | 默认值              | 作用说明                                                     |
| --------------- | ----- | ------------------- | ------------------------------------------------------------ |
| `--data_path`   | str   | `./dataset/Dataset` | 数据集路径。注意不要在路径末尾添加多余空格。                 |
| `--save_path`   | str   | `./metrics`         | 模型及相关指标的保存路径。                                   |
| `--result_path` | str   | `./results`         | 预测结果保存路径。                                           |
| `--model`       | str   | `Transolver`        | 选择训练的模型，可选项包括 Transolver, MLP, GraphSAGE, PointNet, GUNet。默认 Transolver。 |
| `-n, --nmodel`  | int   | 1                   | 训练模型的数量，用于标准差估计。默认值为1。                  |
| `-w, --weight`  | float | 1                   | 表面损失项前的权重。默认值为1。                              |
| `-t, --task`    | str   | `full`              | 训练任务类型，可选 "full"、"scarce"、"reynolds"、"aoa"。默认 "full"。 |
| `-s, --score`   | int   | 0                   | 是否在训练模型后直接进行推理评估，0表示不计算，非0表示计算。默认0。 |
| `--gpu`         | int   | 0                   | 指定使用的GPU编号，默认为0，如无GPU则使用CPU。               |
| `-n_test`       | int   | 3                   | 进行推理的翼型数量，将从给定数据集中随机抽取。默认3个。      |

我们在文件夹`./scripts/`提供了运行的脚本，脚本中默认为单卡执行。您可以使用以下命令执行:

**单卡训练**

```shell
bash scripts/Transolver.sh # for Training Transolver
bash scripts/Evaluation.sh # for Evaluation
```

**多卡训练**

```shell
mpirun -np <num_GPUs> --allow-run-as-root python main.py
```

若在 Docker 容器内运行，多GPU命令可能需加 `--allow-run-as-root`

torchrun启动多节点多卡训练：

```shell
torchrun --standalone --nnodes=<num_nodes> --nproc_per_node=<num_GPUs> main.py
```

如果在支持slurm作业调度系统的环境下进行跨节点并行训练，可以执行如下脚本：

```shell
sbatch slurm.sh
```

注意：您需要将参数`--my_path`更改为数据集路径。`-model`参数可以选择模型，本项目中共支持5个模型Transolver, MLP, GraphSAGE, PointNet, GUNet。可以同时训练多个模型，但是建议一次只训练一个模型。

3. 使用不同设置测试模型。此基准支持四种类型的设置。

| Settings                                     | Argument      |
| -------------------------------------------- | ------------- |
| Use full data                                | `-t full`     |
| Use scarce data                              | `-t scarce`   |
| Test on out-of-distribution Reynolds         | `-t reynolds` |
| Test on out-of-distribution Angle of Attacks | `-t aoa`      |

4. 您也可以选择添加自己的模型。以下是说明：

-在文件夹`./models/`下添加模型文件。

-在`./params.yaml`中添加模型参数详细信息。

-将模型配置添加到`./main.py`中。

-在文件夹 `./scripts/`下添加脚本文件，并更改参数--model。

**许可证** 

Transolver-Airfoil-Design 项目（包括代码和模型参数）在[Apache 2.0](https://github.com/thuml/Transolver/blob/main/LICENSE)许可下提供，可免费用于学术研究和商业用途。

#### EagleMeshTransformer

**模型简介** 

传统上，流体动力学的估计通过解纳维-斯托克斯方程的数值模拟和积分实现，这在高端硬件上依然计算复杂且耗时极大。该问题极具挑战，近期通过机器学习，尤其是图神经网络(GNN)及其变体，在静态场景中固定几何体数据集上进行了训练和评估。我们试图突破现有方法的复杂度限制，提出了一个新的模型、方法和基准。本项目介绍了Eagle数据集，一个包含约110万个二维网格的大规模数据集，数据来源于由移动流源与非线性场景结构相互作用产生的非稳态流体动力学模拟。数据涵盖600个不同的三种类型场景。为在这个具有挑战性的数据集上预测压力和速度，我们设计了一个新的网格变换器，结合了节点聚类、图池化和全局注意力机制，以在一次迭代中学习跨空间距离较远点之间的长距离依赖，而非传统GNN需要多次迭代。实验显示该方法在合成和真实数据集及EAGLE上均优于现有最先进方法。

**模型结构** 

MeshTransformer是一种基于网格变换器的神经网络架构，专门用于复杂湍流流体动力学的预测。其核心特点在于通过节点聚类和图池化将高分辨率非均匀网格压缩为粗粒度表示，从而在降低计算复杂度的同时，保留关键空间结构信息；随后在聚类中心上应用多头自注意力机制，实现单步内全局依赖建模，有效捕捉气流中的长程相互作用。解码器通过图神经网络将粗粒度特征上采样至原始网格，实现速度和压力场的自回归预测。该模型在多个流体数据集上优于现有方法，尤其擅长处理动态、非定常湍流，且注意力机制可自适应气流结构，体现出较强的物理可解释性。

<p align="center">
<img src="./image/Eagle.png" height = "220" alt="" align=center />
<br><br>
<b></b>MeshTransformer 模型架构 
</p>


**数据集准备** 

Eagle数据集中模拟了一架二维无人机在具有不同地面轮廓的二维场景中飞行时产生的复杂气流。尽管场景的几何形状在变化，无人机的轨迹保持不变：无人机从场景中心起飞，并在靠近地面表面悬停。在飞行过程中，两个螺旋桨高速产生的气流相互作用，并与场景结构产生复杂的湍流。为了产生各种不同的模拟结果，我们通过对一定范围内随机采样的点进行插值，程序性地生成大量地面轮廓。插值阶数的选择会导致截然不同的地面轮廓，从而使每次模拟产生完全不同的结果。EAGLE 数据集包含三种主要的几何类型，根据插值方式不同分为：（i）阶梯型（Step）：表面点使用阶梯函数（零阶插值）连接，这会产生非常陡峭的角度，当无人机在阶梯上方悬停时，气流变化剧烈；（ii）三角型（Triangular）：表面点使用线性函数（一阶插值）连接，导致场景中不同位置出现许多小涡流；（iii）样条型（Spline）：表面点使用带平滑边界的样条函数连接，产生长且快速的气流尾迹，偶尔形成复杂的涡流结构。

你可以从[此链接](https://datasets.liris.cnrs.fr/eagle-version1)下载数据集。

模拟数据存储在单个numpy文件(.npz)中，包含二维节点位置、类型、速度和压力信息。边信息存储在另一个文件(`triangles.npy`)中，为三角形顶点三元组。以下为各文件对应的SHA256校验和：

```bash
f1bbc1dc22b0fbc57a5f8d0243d85f6471c43585fb0ecc7409de19996d3de12c  eagle_clusters.tar.gz
f73cb9a443011646fb944e0a634a0d91c20b3d71a8b4d89d55486f9e99bdca78  spline.tar.gz
ac04d3efb539a80d8538fb8214228652b482ab149fc7cc9ecf0b6d119e3b1be7  step.tar.gz
59a2ae96ca5ade7d3772e58b302c4132e1ee003ac239b7e38973ceb480a979e6  triangular.tar.gz
```

将下载的数据移动到`Eagle_dataset`目录中，就像这样:

```bash
EagLe_dataset/
├── Cre/
│   ├── 1/
│   │   ├── 1/
│   │   │   ├── constrained_kmeans_10.npy
│   │   │   ├── constrained_kmeans_20.npy
│   │   │   ├── constrained_kmeans_30.npy
│   │   │   ├── constrained_kmeans_40.npy
│   │   │   ├── sim.npz
│   │   │   └── triangles.npy
│   │   ├── 2/
│   │   └── ...
│   ├── 2/
│   └── ...
├── Spl/
└── Tri/
```

constrained_kmeans_xx.npy是使用clusterize_eagle.py生成的聚类数据，聚类数量分别为10,20,30,40。

**训练** 

**单卡训练：**

使用以下命令训练模型：

```bash
python train_graphvit.py --dataset-path XX --cluster-path XX --model-name "graphvit_10" --output-path "trained_models/graphvit" --n-cluster=10
```

注意：此脚本需要预先计算好的聚类数据，聚类文件可从数据集主页下载。如果需要，也可以用脚本 `clusterize_eagle.py` 重新生成聚类：

```bash
python clusterize_eagle.py --max_cluster_size XXX --geom "Spl" --traj 1
```

多卡训练：

```bash
mpirun -np <num_GPUs>  python train_graphvit.py
```

若在 Docker 容器内运行，多GPU命令可能需加 `--allow-run-as-root`。

torchrun启动多节点多卡训练：

```bash
torchrun --standalone --nnodes=<num_nodes> --nproc_per_node=<num_GPUs> train_graphvit.py
```

如果在支持slurm作业调度系统的环境下进行跨节点并行训练，可以执行如下脚本：

```bash
sbatch slurm.sh
```

**推理**

可使用 `eval_graphvit.py` 脚本评估预训练模型。

本论文使用的指标是压力和速度场的归一化均方误差（Normalized MSE）：

$$
\text{N-RMSE}(T) =  \frac{1}{TB}\sum_{b=1}^B \sum_{t=1}^T\frac{1}{N_b} \sum_{n=1}^{N_b} \frac{\|v_n^b(t) - \hat v_n^b(t)\|_2}{\|\sigma_v\|_2} + \frac{\|p_n^b(t) - \hat p_n^b(t)\|_2}{\|\sigma_p\|_2}
$$

其中：

- $B$：批次数目，索引为 $b$
- $T$：时间步数，索引为 $t$
- $N_b$：第 $b$ 个批次中的节点数，索引为 $n$
- $v_n^b(t)$ 和 $p_n^b(t)$：真实速度与压力
- $\hat v_n^b(t)$ 和 $\hat p_n^b(t)$：预测速度与压力
- $\sigma_v$ 和 $\sigma_p$：速度和压力的标准差（硬编码于数据加载器）

```bash
python eval_graphvit.py --ckpt "./trained_models/graphvit/graphvit_10.nn" --dataset-path ./Eagle_dataset --cluster-path ./Eagle_dataset --n-cluster 10
```

**许可证** 

EagleMeshTransformer 项目（包括代码和模型参数）在[Apache 2.0](https://github.com/eagle-dataset/EagleMeshTransformer/blob/main/LICENSE)许可下提供，可免费用于学术研究和商业用途。

#### CFDbench

**模型简介** 


CFDBench 是一个用于评估在具有各种边界条件、物理特性和域几何形状的流体动力学中机器学习方法的大规模基准。它由计算流体动力学（CFD）中的四个经典问题组成，具有许多不同的操作参数，使其非常适合测试替代模型的推理时间泛化能力。这种泛化能力对于在将替代模型应用于新问题时避免昂贵的重新训练至关重要。模型参照[CFDBench ](https://arxiv.org/abs/2310.05963) 中的开源模型代码进行构建。

<p align="center">
<img src="./image/flow-examples.png" height = "140" alt="" align=center />
<br><br>
<b></b> 
</p>


**模型结构** 


模型的基本类型是自回归和非自回归：

- 自回归模型:
  - Auto-FFN
  - Auto-DeepONet
  - Auto-EDeepONet
  - Auto-DeepONetCNN
  - ResNet
  - U-Net
  - FNO
- 非自回归模型
  - FFN
  - DeepONet

- 自回归:
  - 预测方式：逐步迭代预测，基于前一时刻流场 u(t−Δt) 预测下一时刻 u(t)，类似传统数值方法的时间步进。
  - 灵活性限制：输入输出需网格化表示，可能丢失流场尖锐变化区域的信息。
  - 误差积累：多步预测时误差显著积累（管流问题中15步内误差增长1000倍）。
  - 计算效率：单步推理快（约5–10ms），但多步预测需逐步计算，整体较慢；模型参数量大（如FNO达118万参数）。
  - 适用场景：在无源项（如重力）问题（空腔流）或周期性流动（圆柱绕流涡街）表现较好。
- 非自回归
  - 预测方式：直接预测任意时空点 (x,y,t) 的值，无需时间迭代。
  - 灵活性优势：网格无关性（可在任意位置输出），适用于复杂几何域问题。
  - 误差稳定性：多步预测误差不积累，但单步绝对误差通常高于自回归模型。
  - 计算效率：训练参数量少（如DeepONet仅14万参数），但单点查询效率低；整体长时预测更快。
  - 适用场景：在流场变化平缓的问题（空腔流、坝流）表现较好，但在管流和圆柱绕流中收敛困难。

<p align="center">
<img src="./image/input-output-overview.png" height = "300" alt="" align=center />
<br><br>
<b></b>自回归和非自回归模型示意图 
</p>


**数据集准备** 

数据集中包括的四个流动问题，

- `cavity`: 顶盖驱动方腔流
- `tube`: 管道流动
- `dam`: 坝流
- `cylinder`: 圆柱扰流

对于每个问题，我们生成具有不同操作参数的流动，这是我们用来指三种条件的组合的术语：(1)边界BC，(2)流体物理性质(PROP)，和(3)场的几何形状(GEO)。每种运行参数对应一个子集。在每个子集中，相应的操作条件是变化的，而其他参数保持不变。数据使用npy文件存储，是NumPy 使用的标准二进制文件格式。每组数据下包含u.npy和v.npy以及一个json文件（用于描述这组数据对应的物理条件）

用数值算法生成数据后，将其插值到64x64的网格中，插值前的原始数据非常大。下面的链接是插值数据：

插值数据 (~13.4GB):

- [HuggingFace](https://huggingface.co/datasets/chen-yingfa/CFDBench)

原始数据 (~460GB):

- [HuggingFace](https://huggingface.co/datasets/chen-yingfa/CFDBench-raw)
- [Baidu Drive (百度网盘)](https://pan.baidu.com/s/1p0q60cv2hFZ7UcIf3XKSaw?pwd=cfd4) (提取码: cfd4)

将下载的数据移动到`data`目录中，如下所示

```
▼ data/
    ▼ cavity/
        ▼ bc/
        ▼ geo/
        ▼ prop/
    ► tube/
    ► dam/
    ► cylinder/
args.py
train_auto.py
train.py
README.md
```

**训练** 

**单卡训练**

运行`train.py`或`train_auto.py`分别训练非自回归或自回归模型。使用`--model`指定模型，它必须是以下之一：

| Model                           | Value for `--model` | Script          |
| ------------------------------- | ------------------- | --------------- |
| Non-autoregrssive FFN           | `ffn`               | `train.py`      |
| Non-autoregressive DeepONet     | `deeponet`          | `train.py`      |
| Autoregressive Auto-FFN         | `auto_ffn`          | `train_auto.py` |
| Autoregressive Auto-DeepONet    | `auto_deeponet`     | `train_auto.py` |
| Autoregressive Auto-EDeepONet   | `auto_edeeponet`    | `train_auto.py` |
| Autoregressive Auto-DeepONetCNN | `auto_deeponet_cnn` | `train_auto.py` |
| Autoregressive ResNet           | `resnet`            | `train_auto.py` |
| Autoregressive U-Net            | `unet`              | `train_auto.py` |
| Autoregressive FNO              | `fno`               | `train_auto.py` |

例如，使用FNO模型模拟方腔流子集中的所有子集：

```bash
python train_auto.py --model fno --data_name cavity_prop_bc_geo
```

使用DeepONet模型模拟坝流中的 PROP + GEO 子集：

```bash
python train.py --model deeponet --data_name dam_prop_geo
```

默认情况下，结果将保存到`./result/`目录，但可以使用`--output_dir`参数进行自定义。

**多卡训练：**

```shell
mpirun -np <num_GPUs> --allow-run-as-root python train_auto.py --model unet --data_name tube_prop_bc_geo
```

若在 Docker 容器内运行，多GPU命令可能需加 `--allow-run-as-root`。

torchrun启动多节点多卡训练：

```bash
torchrun --standalone --nnodes=<num_nodes> --nproc_per_node=<num_GPUs> train_auto.py ...
```

如果在支持slurm作业调度系统的环境下进行跨节点并行训练，可以执行如下脚本：

```bash
sbatch slurm.sh
```

如需更多选项，如模型超参数，请运行`python train.py -h`或`python train_auto.py -h`。

注：在cylinder数据集中使用自回归模型训练时，会生成当前目录下生成dataset目录，用于存储预处理后的数据，这样在使用其他模型时能直接读取。

**推理**

运行`train.py` 或 `train_auto.py`时使用`--mode test`参数

**超算互联网使用**

商品地址：[商品详情](https://www.scnet.cn/ui/mall/detail/goods?type=software&common1=MODEL&shopId=1846026866430099458&id=1879791455967301633&resource=MODEL&keyword=cfdbench)

**许可证** 

CFDbench 项目（包括代码和模型参数）在[Apache 2.0]([luo-yining/CFDBench: A large-scale benchmark for machine learning methods in fluid dynamics](https://github.com/luo-yining/CFDBench))许可下提供，可免费用于学术研究和商业用途。

#### BENO

**模型简介** 

边界嵌入神经算子（BENO）是一个新型的算子网络，该算子将复杂边界形状和非均匀边界值合并到椭圆偏微分方程的求解中。

**模型结构** 

BENO模型架构如下所示：

<p align="center">
<img src="./image/beno_arch.png" height = "220" alt="" align=center />
<br><br>
<b></b>BENO模型架构 
</p>


**数据集准备** 

10 个 4-Corners 例题的样本数据集文件位于 "data/" 目录下。完整的数据集文件可以通过[此链接](https://drive.google.com/file/d/11PbUrzJ-b18VhFGY_uICSciCkeGrsaTZ/view)下载。要在特定边界类型上运行实验，请将链接中的文件下载到本地仓库的 "data/" 文件夹中。BC_Nxx_xc_all.npy，RHS_Nxx_xc_all.npy，SOL_Nxx_xc_all.npy分别代表特定分辨率和形状的边界信息，源项和解项。

除此之外，我们还提供了精简的数据集，它位于data目录下，仅包含10组数据，用于做快速训练和推理。

将数据集解压后放入当前目录下的data文件夹中，就像这样

```bash
▼ data/
  ► Dirichlet/
  ► Neumann/
analysis.py
slurm.sh
train.py
run_beno.ipynb
README.md
```

**训练** 

**单卡训练：**

使用以下命令训练BENO，具体使用哪个数据集可以在代码中更改

```bash
python train.py --dataset_type=32x32 --epochs 1000
```

运行`python train.py -h`可以查看各参数作用

多卡训练：

```bash
mpirun -np <num_GPUs> --allow-run-as-root python train.py
```

若在 Docker 容器内运行，多GPU命令可能需加 `--allow-run-as-root`。

torchrun启动多节点多卡训练：

```bash
torchrun --standalone --nnodes=<num_nodes> --nproc_per_node=<num_GPUs> train.py
```

如果在支持slurm作业调度系统的环境下进行跨节点并行训练，可以执行如下脚本：

```bash
sbatch slurm.sh
```

**推理**

要分析结果，请使用以下命令：

```code
python analysis.py 
```

**许可证** 

BENO 项目（包括代码和模型参数）在[Apache 2.0](https://github.com/AI4Science-WestlakeU/beno/blob/main/LICENSE)许可下提供，可免费用于学术研究和商业用途。

#### PDENNEval

**模型简介** 

这是一个求解PDE的模型集，包括8个微分方程的神经网络模型。模型参照[PDENNEval](https://www.ijcai.org/proceedings/2024/573) 中的开源模型代码进行构建。

**模型结构** 

PDENNEval 对 8 种用于偏微分方程（PDE）的神经网络（NN）方法进行了全面和系统的评估，其中包括 2 种基于函数学习的神经网络方法： [PINN](https://www.sciencedirect.com/science/article/abs/pii/S0021999118307125), [WAN](https://arxiv.org/abs/1907.08272) 以及 6 种基于算子学习的神经网络方法： [U-Net](https://arxiv.org/abs/1505.04597), [MPNN](https://arxiv.org/abs/2202.03376), [FNO](https://arxiv.org/abs/2010.08895), [DeepONet](https://arxiv.org/abs/1910.03193), [PINO](https://arxiv.org/abs/2111.03794), [U-NO](https://arxiv.org/abs/2204.11127). 在这个代码库中，我们提供了所有评估方法的代码参考。

**数据集准备** 

我们评估中使用的数据来自两个来源： [PDEBench](https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi:10.18419/darus-2986) 和自生成的数据。

PDEBench 提供了涵盖广泛偏微分方程（PDE）的大规模数据集。可以从 [DaRUS 数据库](https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi:10.18419/darus-2986) 下载这些数据集。我们工作中使用的数据文件如下：

| PDE                   |                          文件名                          | 文件大小 |
| :-------------------- | :------------------------------------------------------: | :------: |
| 1D Advection          |              1D_Advection_Sols_beta0.1.hdf5              |   7.7G   |
| 1D Diffusion-Reaction |                ReacDiff_Nu0.5_Rho1.0.hdf5                |   3.9G   |
| 1D Burgers            |               1D_Burgers_Sols_Nu0.001.hdf5               |   7.7G   |
| 1D Diffusion-Sorption |                  1D_diff-sorp_NA_NA.h5                   |   4.0G   |
| 1D Compressible NS    |      1D_CFD_Rand_Eta0.1_Zeta0.1_periodic_Train.hdf5      |   12G    |
| 2D Compressible NS    | 2D_CFD_Rand_M0.1_Eta0.1_Zeta0.1_periodic_128_Train.hdf5  |   52G    |
| 2D Darcy Flow         |             2D_DarcyFlow_beta1.0_Train.hdf5              |   1.3G   |
| 2D Shallow Water      |                     2D_rdb_NA_NA.h5                      |   6.2G   |
| 3D Compressible NS    | 3D_CFD_Rand_M1.0_Eta1e-08_Zeta1e-08 _periodic_Train.hdf5 |   83G    |

自生成数据

| PDE                              | 文件大小 |                           下载链接                           |
| :------------------------------- | :------- | :----------------------------------------------------------: |
| 1D Allen-Cahn 方程               | 3.9G     | [链接](http://aisccc.cn/database/data-details?id=52&type=resource) |
| 1D Cahn-Hilliard 方程            | 3.9G     | [链接](http://aisccc.cn/database/data-details?id=48&type=resource) |
| 2D Allen-Cahn 方程               | 6.2G     | [链接](http://aisccc.cn/database/data-details?id=56&type=resource) |
| 2D Black-Scholes-Barenblatt 方程 | 6.2G     | [链接](http://aisccc.cn/database/data-details?id=53&type=resource) |
| 3D Euler 方程                    | 83G      | [链接](http://aisccc.cn/database/data-details?id=54&type=resource) |
| 3D Maxwell 方程                  | 5.9G     | [链接](http://aisccc.cn/database/data-details?id=55&type=resource) |

**训练** 

具体的代码保存在 `src` 目录下。各方法的相关代码文件和详细指南保存在以方法名命名的子目录中。

以DeepONet为例：

训练

1. 检查配置文件中的以下参数：
   1. `file_name` 和 `saved_folder` 路径是否正确；
   2. `if_training` 是否为 `True`；
2. 设置训练超参数，如学习率、批大小等。可以使用我们提供的默认值；
3. 运行命令：

```bash
CUDA_VISIBLE_DEVICES=0 python train.py ./configs/${config_filename}
# 示例：CUDA_VISIBLE_DEVICES=0 python train.py ./config/config_2D_Darcy_Flow.yaml
```

继续训练

1. 修改配置文件：
   1. 确保 `if_training` 为 `True`；
   2. 设置 `continue_training` 为 `True`；
   3. 将 `model_path` 设置为重新训练所用的检查点路径；
2. 运行命令：

```bash
CUDA_VISIBLE_DEVICES=0 python train.py ./config/${config_filename}
```

测试

1. 修改配置文件：
   1. 将 `if_training` 设置为 `False`；
   2. 将 `model_path` 设置为待评估模型的检查点路径；
2. 运行命令：

```bash
CUDA_VISIBLE_DEVICES=0 python train.py ./config/${config_filename}
```

**超算互联网使用**

商品地址：[商品详情](https://www.scnet.cn/ui/mall/detail/goods?type=software&shopId=1846026866430099458&common1=MODEL&id=1871162040368062465&resource=MODEL)

**许可证** 

PDENNEval 项目（包括代码和模型参数）在[Apache 2.0](https://github.com/Sysuzqs/PDENNEval/blob/main/LICENSE)许可下提供，可免费用于学术研究和商业用途

#### Pinnsformer

**模型简介** 

物理信息神经网络（PINNs）作为一种有潜力的深度学习框架，已崭露头角，用于近似求解偏微分方程（PDEs）的数值解。然而，传统的基于多层感知（MLP）的PINNs忽视了实际物理系统中固有的重要时间依赖性，因此无法全局传播初始条件约束，并在不同场景下准确捕捉真实解。PINNsFormer通过利用多头注意力机制来捕捉时间依赖性，从而能够更准确地近似PDE解。PINNsFormer将点式输入转换为伪序列，并用序列损失取代点式PINNs损失。模型参照[PDENNEval](https://arxiv.org/abs/2307.11833) 中的开源模型代码进行构建。

**模型结构** 

项目中涉及到了多个模型的对比，下面是代码中提到的各个关键词的具体描述和参考文献：

PINNsFormer：[PINNsFormer]((https://arxiv.org/abs/2307.11833))结合了Transformer的注意力机制优势和专门设计的时空嵌入方法，实现了在物理信息神经网络中的高效且准确的时空依赖建模。

PINN：[经典的PINN](https://arxiv.org/abs/1711.10561)方法通过将物理方程作为损失函数直接融入神经网络训练，实现了数据驱动与物理约束的结合，但通常依赖简单的前馈网络结构，难以高效捕捉复杂的时空依赖关系。

QRes：[QRes（quadratic residual networks）](https://doi.org/10.1137/1.9781611976700.76)模型通过在每层神经元中引入二次残差非线性，有效提升了网络的表达能力和参数效率，实现了较普通深度神经网络更快的收敛速度和更优的偏微分方程正逆问题求解性能。

FLS：[FLS（First-Layer Sine）](https://doi.org/10.1109/TAI.2022.3192362)通过在PINN中对输入进行正弦映射，显著增强了输入梯度的多样性，有效避免PINN训练中常见的局部极小值困境，实现了对高频物理模式的更好拟合和更稳定的收敛。

NTK：[NTK（Neural Tangent Kernel）](https://doi.org/10.1016/j.jcp.2021.110768)方法通过分析PINNs在无限宽度极限下的训练动力学，揭示了不同损失项收敛速度差异，并提出基于NTK特征值的自适应梯度下降算法，有效提升了训练收敛的稳定性和效率。

**数据集准备** 

我们有四种场景用于求解偏微分方程（PDEs），每个场景都包括四种不同的模型构建方法的比较。

我们为一维反应方程、一维波动方程、对流方程和纳维-斯托克斯方程提供了相应的`Notebook`。这些演示包含了训练、测试以及获取真实数据的所有代码。

在1d_reaction目录中，针对一维反应方程，我们提供了pinnsformer方法和其他三种方法的训练，测试和可视化结果做对比。

在1d_wave目录中，针对一维波动方程，我们提供了pinnsformer方法和其他三种方法的训练，测试和可视化结果做对比。

在convection目录中，针对对流方程，我们提供了pinnsformer方法和其他三种方法的训练，测试和可视化结果做对比。

在navier_stokes目录中，针对纳维-斯托克斯方程，我们提供了pinnsformer方法和其他三种方法的训练，测试和可视化结果做对比。

下面是对流方程和纳维-斯托克斯方程所需要数据集，用于读取初始状态和作为真实值对比：

[Baidu Drive (百度网盘)](https://pan.baidu.com/s/1pM4ICc6FJX5pLF7WEoozxQ?pwd=5gha) (提取码: 5gha)

下载完数据放入对应的文件夹即可。

**训练** 

以一维反应方程为例，其目录结构如下：

```
project_root/
└── 1d_reaction/                    
    │
    ├── notebook/                   # Jupyter笔记本，用于交互式训练测试与可视化
    │   ├── 1d_reaction_pinnsformer.ipynb  # PINNsFormer方法的训练测试演示
    │   ├── 1d_reaction_pinns.ipynb        # 经典PINN方法演示
    │   ├── 1d_reaction_fls.ipynb          # FLS方法演示
    │   ├── 1d_reaction_qres.ipynb         # QRes方法演示
    │
    │
    ├── 1d_reaction_pinnsformer.py  # PINNsFormer模型训练和预测代码
    ├── 1d_reaction_pinns.py        # 经典PINN模型训练和预测代码
    ├── 1d_reaction_fls.py          # FLS模型训练和预测代码
    ├── 1d_reaction_qres.py         # QRes模型训练和预测代码

```

PINNsFormer模型训练和预测：

```bash
python 1d_reaction_pinnsformer.py
```

经典PINN模型训练和预测：

```bash
python 1d_reaction_pinns.py
```

FLS模型训练和预测：

```bash
python 1d_reaction_fls.py
```

QRes模型训练和预测：

```bash
python 1d_reaction_qres.py
```

训练完成后会在当前目录下生成`model`文件夹和`result`文件夹，分别用于存储训练好的模型和可视化的预测结果。

**超算互联网使用**

商品地址：[商品详情]([商品详情](https://www.scnet.cn/ui/mall/detail/goods?type=software&shopId=1846026866430099458&common1=MODEL&id=1870355331497668610&resource=MODEL))

**许可证** 

PDENNEval 项目（包括代码和模型参数）在[Apache 2.0](https://github.com/AdityaLab/pinnsformer)许可下提供，可免费用于学术研究和商业用途

### 固体力学（AI for Solid）

#### Plane_stress 

**模型简介** 

该项目是一个基于物理信息神经网络（PINN）的平面应力问题求解器。

实现了论文中《物理信息神经网络方法求解平面应力问题》算例二（带缺陷板的平面应力分析）PINN的求解过程。针对左下角含1/4圆孔的正方形板，在复杂边界条件和正弦分布荷载作用下，通过PINN方法无网格求解位移场和应力场，有效避免了传统有限元的剪切锁死问题。

弹性模量 E 为5Pa，泊松比 μ 为 0.3。正方形边长为 1m，圆的圆心在（0，0）处，半径为 0.2m，在正方形板的右侧施加大小为 q=sin（y*π/2）的分布力。

<p align="center">
<img src="./image/plane.png" height = "250" alt="" align=center />
<br><br>
<b></b> 缺陷板结构图
</p>

应力边界条件为：
$$
\begin{cases}
\sigma_{xx}(1,y) = \sin\left(\frac{\pi}{2} \times y\right) \\
\sigma_{xy}(x,0) = 0 \\
\sigma_{xy}(0,y) = 0 \\
\sigma_{xy}(1,y) = 0 \\
\sigma_{xy}(x,1) = 0 \\
\sigma_{yy}(x,1) = 0
\end{cases}
$$
弧线应力边界条件为：
$$
\begin{cases}
\sigma_{xx} n_x + \sigma_{xy} n_y = 0 \\
\sigma_{xy} n_x + \sigma_{yy} n_y = 0
\end{cases}
$$
其中，$n_x$ 和 $n_y$ 分别是弧线法向量与 $x$, $y$ 轴线的余弦值。

其中，$n_x$ 和 $n_y$ 分别是弧线法向量与 $x$, $y$ 轴线的余弦值。

位移边界条件为：
$$
\begin{cases}
u_x(0,y) = 0 \\
u_y(x,0) = 0
\end{cases}
$$
施加在右侧的分布载荷为：
$$
q = \sin\left(\frac{\pi}{2} \times y \right)
$$

**模型结构**

本项目中的物理信息神经网络（PINN）采用多层全连接神经网络（Fully Connected Neural Network, FCNN）作为基础结构。网络输入为空间坐标，输出为目标物理场变量（如应力和位移）。网络通过自动微分技术嵌入物理方程约束，使得模型在满足数据拟合的同时严格遵守对应的偏微分方程（PDE）。

**数据集准备**

物理驱动的 PINN（Physics-Informed Neural Network）无需传统的训练数据，仅依赖于空间域中的采样点。在本项目中，采样点通过在空间域内随机生成的方式构建，为模型提供计算与约束所需的网格节点。

**训练**

**单卡训练**

```shell
python Train.py 
```

推理

```shell
python Inference.py 
```



## 材料化学（AI for Chemistry)

#### MACE

**模型简介**

MACE是一种基于图神经网络（GNN）技术的深度学习模型，主要用于材料科学和化学领域的原子级性质预测。该模型通过图卷积网络（GNN）来建模分子和晶体中的原子之间的相互作用，利用原子级别的信息进行训练，能够精准预测材料的能量、力、应力等物理量。MACE模型通过处理原子间的局部和全局特征，提供了强大的表达能力，适应性强，广泛应用于分子动力学模拟和材料设计等任务。

**模型结构** 

MACE采用图神经网络（GNN）作为基础架构，通过以下几个关键步骤进行建模：

1. **输入阶段**：模型接收原子图数据作为输入，每个原子节点表示一个原子，边表示化学键。每个节点包含原子的类型、电子结构等信息。
2. **图卷积阶段**：通过图卷积层，MACE能够从邻居原子节点中聚合信息，捕捉原子之间的相互作用关系。通过多层图卷积，模型提取局部和全局特征，学习原子间的复杂关系。
3. **全局特征聚合**：除了局部的原子交互信息外，MACE还通过全局特征聚合来整合分子或晶体的整体结构特征，进一步提高了对长程相互作用的建模能力。
4. **输出阶段**：经过多层图卷积和全局信息聚合后，MACE通过全连接层输出预测值，例如材料的能量、力、应力等物理量。

这一结构使得MACE能够在分子和材料科学领域有效应用，帮助实现更精确的预测和模拟

**数据集准备**

测试训练数据集可以从/work/share/ac8hkycjba/osdatasets/MACE下载。

用户可自备数据集进行训练，也可从超算互联网中在商城中搜索MPtrj数据集进行下载和使用。

MACE模型相关文件夹解释（若没有相关文件夹需要自行建立)

- data：下载的数据集文件夹

- checkpoints ：中间快照（epoch 粒度，方便恢复训练）。

- MACE_models ： 最终模型 & 评估结果（成品模型、编译版、评估 extxyz）。也可存放预训练模型可以 从/work/share/ac8hkycjba/osmodels/mace 下载。

- results ：训练日志 & 指标记录（loss、mae、rmse、绘图）。

- logs:  存放训练日志等信息。

- scripts： 存放脚本：转换为支持lammps的模型

**训练**

   将下载的训练数据与验证数据放到合适路径即data里面。

   运行脚本开始训练

   **直接在计算节点** 

   指定 训练目录、验证目录、输出目录、任务类型、监督类型以及 基础模型 checkpoint：（举例）

```bash
     #单节点单卡
    python run_train.py \
      --model="MACE" \
      --name="mace01" \
      --model_dir="./MACE_models" \
      --seed=123 \
      --device="cuda" \
      --r_max=4.0 \
      --batch_size=10 \
      --max_num_epochs=100 \
      --train_file="./data/solvent_xtb_train_200.xyz" \
      --test_file="./data/solvent_xtb_test.xyz" \
      --valid_fraction=0.10 \
      --energy_key="energy_xtb" \
      --forces_key="forces_xtb" \
      --E0s=average \
      --swa
```

```bash
    #单节点多卡
    export OMP_NUM_THREADS=1
    export HIP_VISIBLE_DEVICES=0,1,2,3
    torchrun \
      --nnodes=1 \
      --nproc_per_node=4 \
      --rdzv_backend=c10d \
      --rdzv_endpoint=127.0.0.1:29505 \
      run_train.py \
      --name='mace01' \
      --model='MACE' \
      --model_dir="./MACE_models" \
      --num_channels=32 \
      --max_L=0 \
      --r_max=4.0 \
      --train_file='./data/solvent_xtb_train_200.xyz' \
      --valid_fraction=0.10 \
      --test_file='./data/solvent_xtb_test.xyz' \
      --energy_key='energy_xtb' \
      --forces_key='forces_xtb' \
      --batch_size=10 \
      --max_num_epochs=100 \
      --swa \
      --seed=123 \
      --distributed \
      --device='cuda' \
      --num_workers=8
```

   **参数解释：**

- `--name='mace01'`
  当前训练的实验名，输出文件通常会带上这个前缀。

- `--model='MACE'`
  指定训练模型类型，这里是 MACE。

- `--model_dir="./MACE_models"`
  指定训练生成的模型的目录。

- `--num_channels=32`
  网络隐藏层通道数，决定模型容量。

- `--max_L=0`
  最大角动量阶数 L（决定张量分解复杂度），0 表示只用标量部分。

- `--r_max=4.0`
  截断半径（Å），邻居原子搜索的 cutoff。

- `--train_file='./data/solvent_xtb_train_200.xyz'`
  训练集文件路径。

- `--valid_fraction=0.10`
  从训练数据中划分 10% 作为验证集。

- `--test_file='./data/solvent_xtb_test.xyz'`
  测试集文件路径。

- `--energy_key='energy_xtb'`
  数据文件里能量字段的 key。

- `--forces_key='forces_xtb'`
  数据文件里原子受力字段的 key。

- `--batch_size=10`
  每个进程的 batch 大小。

- `--max_num_epochs=100`
  最大训练 epoch 数。

- `--swa`
  开启 SWA（Stochastic Weight Averaging），帮助收敛更稳。

- `--seed=123`
  随机数种子，保证结果可复现。

- `--distributed`
  启用分布式训练模式。

- `--device='cuda'`
  指定设备，这里是 GPU。

- `--num_workers=8`
  DataLoader 的工作线程数（每个进程的 dataloader 开 8 个 CPU worker）

  **在登录节点提交作业：**

   1.**单节点多卡**：根据需求修改train_one_node_multi_device.sh，脚本中的资源参数，配置文件中也可以修改要微调的模型检查点路径。

```bash
sbatch train_one_node_multi_device.sh
```

​       2.**多节点多卡**：根据需求修改finetune_multi_node_multi_device.sh，脚本中的资源参数，配置文件中也可以修改要微调的模型检查点路径。

```bash
sbatch train_multi_node_multi_device.sh
```

**评估和推理**

​     **运行脚本**

```bash
python eval_configs.py \
  --configs="./data/solvent_xtb_test.xyz" \
  --model="./MACE_models/mace01_run-123.model" \
  --output="./MACE_models/mace01_eval.xyz" \
  --device=cuda \
  --batch_size=32
```

​       configs//用于评估的数据集

​       model//你下载好的模型文件 或者训练好的模型文件

  **输出文件**：`MACE_models/mace01_eval.xyz`，包含原始结构 + MACE 模型预测的能量、力（和可选应力/贡献）。

  **终端时间输出**：

-  batch 平均时间
-  每个结构平均时间
-  总前向时间（纯推理）
-  整体墙钟时间（数据加载 + 推理）。

**许可证**

MACE项目包括（代码和模型参数）在[Apache 2.0](https://github.com/bytedance/Protenix/blob/main/LICENSE)许可下提供，可免费用于学术研究和商业用途。

#### UMA

**模型简介**

UMA 模型是 Meta FAIR 团队提出的一类原子级通用基础模型，旨在提升化学与材料科学（如药物发现、储能与半导体制造）的计算效率和预测精度。该模型在超过 50 亿个独特的 3D 原子结构数据上进行训练，是迄今为止规模最大的原子级建模工作。研究表明，即便在无需微调的情况下，UMA 也能够在分子、材料和催化剂等多种任务中达到甚至超越专用模型的精度。UMA 结合了高效推理与大规模模型容量，为构建跨任务、跨领域的通用 AI 科学模型奠定了基础。

**模型架构**

UMA 的核心创新在于引入了 **线性专家混合（MoLE）架构**。在推理过程中，路由器会根据任务类型和输入结构，仅激活少量专家网络（约 5000 万参数），从而在保持高速推理的同时支持总规模超过十亿参数的模型。模型输入包括任务类别（如 OMol、OC20、OMat、ODAC 等）、原子三维结构、系统电荷和自旋多重度等，经过任务嵌入与结构嵌入后，信息被送入 MoLE 专家网络进行学习与预测，最终输出能量（Energy）、力（Forces）和应力（Stress）等物理量。通过多任务学习与专家路由机制，UMA 实现了高效、灵活且具备强泛化能力的跨任务建模。

**模型训练的数据集**

UMA 模型在 5 个具有不同理论水平的不同 DFT 数据集（omol,oc20.omat24.omc25,odac）上进行训练。UMA 任务是指与该 DFT 数据集关联的特定理论级别。UMA 学习给定任务的嵌入。因此，在推理时，用户必须指定他们想要使用 5 个嵌入中的哪一个来生成具有他们想要的 DFT 理论级别的输出。

- oc20 ：https://fair-chem.github.io/catalysts/datasets/oc20.html
- Omat：https://fair-chem.github.io/inorganic_materials/datasets/omat24.html
- Omol:https://huggingface.co/facebook/OMol25
- OMC：https://huggingface.co/facebook/OMC25
- ODAC：https://huggingface.co/facebook/ODAC25

UMA模型相关文件夹解释（若没有相关文件夹需自行建立）

- checkpoint：存放预训练模型。

- configs：基础的配置yaml模板，这些文件会被其他脚本用到，会将其中的一些空着的内容进行填充。

- dataset：下载的数据集文件夹

- inference：推理的脚本

- log：微调产生的日志

- models:里面存放一些底层的基础权重文件和配置文件

- scripts：一些脚本用来处理数据集转换为uma模型支持的数据集同时生成微调所需的配置文件

- uma_fineune_runs：存放微调的产生的输出结果比如权重文件等。

**微调数据集准备**:

> [!NOTE]
>
> 数据集必须采用 ASE-lmdb 格式，唯一的要求是您需要具有可由 ase.io.read 例程读取为 ASE 原子对象的输入文件，并且它们包含正确格式的能量（力、应力）。我们提供了一个简单的脚本来帮助从各种输入格式（cifs、traj、extxyz 等）生成 ASE-lmdb 数据集，以及一个可直接用于微调的微调 yaml 配置。

在configs文件夹下是一些脚本用于填充的基础yaml模板，此脚本基于模板生成微调所需的配置文件：数据任务 YAML（energy / energy+forces / energy+forces+stress）,微调顶层 YAML（指定 base model 与数据路径） 将原始训练数据与验证数据放到合适路径。    

要确保数据中包含与选择的任务一致的标签：

- e → 需要 energy
- ef → 需要 energy + forces
- efs → 需要 energy + forces + stress

**运行脚本**

指定 训练目录、验证目录、输出目录、任务类型、监督类型以及 基础模型 checkpoint：（举例）

```bash
   python scripts/create_uma_finetune_dataset.py --train-dir ./dataset/oc20/s2ef_200k_uncompressed --val-dir ./dataset/oc20/s2ef_val_id_uncompressed --output-dir ./dataset/oc20/uma_oc20_finetune --uma-task oc20 --regression-tasks ef --num-workers 16
```

```bash
    代码解释
    --train-dir   ./dataset/oc20/s2ef_200k_uncompressed \ #训练目录的路径 下载完后保证文件夹下只有extxyz文件
    --val-dir     ./dataset/oc20/s2ef_val_id_uncompressed \  #验证目录的路径，下载完后保证文件夹下只有extxyz文件
    --output-dir  ./dataset/oc20/uma_oc20_finetune \  #输出目录的路径
    --uma-task    oc20 \  #任务名（如 oc20, omat, omol）
    --regression-tasks ef \  #监督类型
    --num-workers 16 #并行处理 worker 数
```

输出目录结构

```bash
  ./dataset/oc20/uma_oc20_finetuneuma_oc20_finetune/
    ├─ train/        # 转换后的训练集 ASE-DB
    ├─ val/          # 转换后的验证集 ASE-DB
    ├─ data/
    │  └─ uma_conserving_data_task_energy_force.yaml   # 已填充
    └─ uma_sm_finetune_template.yaml   # 已填充
```

注意：自行在配置文件中checkpoint_location:  目前默认设置./checkpoint/uma-s-1p1.pt

预训练模型下载[脸书/UMA ·拥抱脸](https://huggingface.co/facebook/UMA) 下载完毕后需要一定的调整才能进行使用

```
python ./scripts/convert model.py ./checkpoint/uma-s-1p1.pt --out ./checkpoint/uma-s-1p1 converted.pt
```

然后修改用于微调的微调 yaml 配置中的checkpoint_location: ./checkpoint/uma-s-1p1_converted.pt（你也可以在configs文件夹下修改用于填充的基础yaml模板中的checkpoint_location:，将这里设置为你需要微调的模型路径，以后生成的配置文件都将以此进行微调）

**微调**

**直接在计算节点：**

单节点多卡

```bash
  python train.py -c ./dataset/oc20/uma_oc20_finetune/uma_sm_finetune_template.yaml ##指明你生成的配置文件路径  （你可以修改配置文件中的卡的个数 默认是1）
```

**在登录节点提交作业：**
​        1.单节点多卡：根据需求修改finetune_one_node_multi_device.sh，脚本中的资源参数，配置文件中也可以修改要微调的模型检查点路径。

```bash
   sbatch finetune_one_node_multi_device.sh
```

  2.多节点多卡：根据需求修改finetune_one_node_multi_device.sh，脚本中的资源参数，配置文件中也可以修改要微调的模型检查点路径。

```bash
   sbatch finetune_multi_node_multi_device.sh
```

**推理**

   1.单个分子或晶体等推理

```bash
    python Relax\ an\ adsorbate\ on\ a\ catalytic\ surface.py
    python Calculate\ a\ spin\ gap.py
    python Relax\ an\ inorganic\ crystal.py
    python Run\ molecular\ MD.py
```

  E：表示推理拿到能量的时间，F：表示拿到力的时间，LBFGS 平均每步 的时间
​      [inference] forces call avg（每次力计算的平均用时）
​      总时间＝[MD] total / avg per step。

2. 批量推理

​    将下载的数据集放到dataset文件夹中

```bash
    python Batch\ inference\ using\ a\ dataset\ and\ a\ dataloader.py
```

​    每批推理耗时：[Batch i] inference ... ms（只测 predict()）。
​            总推理时间：[Inference] total predict() time（把所有 batch 的 predict() 时间相加）。
​            总时间：[Total wall] end-to-end time（整段循环的壁钟时间，含数据装载/组批/打印等）

**许可证**

UMA项目包括（代码和模型参数）在[Apache 2.0](https://github.com/bytedance/Protenix/blob/main/LICENSE)许可下提供，可免费用于学术研究和商业用途。


# 多学科数据集支持

## 地球科学

#### ERA5_0.25度再分析数据集 

新一代体验区(BW1000)环境下，存放有多年份、多变量的气象ERA5-0.25度-h5文件(年份和变量在持续扩展中)；



目前提供2001～2009共9年、72个陆地及大气变量、6小时分辨率的h5文件，具体可通过文件查看可用数据及年份：/public/onestore/onedatasets/ERA5/newh5/metadata.json；



onescience通过onescience.datapipes.climate.ERA5HDF5Datapipe接口提供数据读取，需要用户在conf/config.yaml文件中设置channels指定所需变量（陆地变量直接使用名称，大气变量命名为变量_气压，不确定名字的可参考metadata.json）。

下述以Fourcastnet为例展示ERA5数据获取方法，具体也可在onescience/example/earth/fourcastnet中参考。

Fourcastnet需要20变量，在conf/config.yaml中指定相关参数，同时将数据路径设置为新一代体验区数据路径：

```
channels:  ['10m_u_component_of_wind', '10m_v_component_of_wind', '2m_temperature', 'mean_sea_level_pressure','geopotential_1000', 'geopotential_925', 'geopotential_850', 'geopotential_700', 'geopotential_600', 'geopotential_500','geopotential_400', 'geopotential_300', 'geopotential_250', 'geopotential_200', 'geopotential_150', 'geopotential_100', 'geopotential_50','specific_humidity_1000', 'specific_humidity_925', 'specific_humidity_850']

stats_dir: "/public/onestore/onedatasets/ERA5/newh5/stats/" 
static_dir: "/public/onestore/onedatasets/ERA5/newh5/static/" 
data_dir: "/public/onestore/onedatasets/ERA5/newh5" 
```

在主函数train.py中，通过下述方法构造dataloader以及获取数据

```
from onescience.datapipes.climate import ERA5HDF5Datapipe

train_dataset = ERA5HDF5Datapipe(params=cfg, distributed=dist.is_initialized())
train_dataloader, train_sampler = train_dataset.train_dataloader()

val_dataset = ERA5HDF5Datapipe(params=cfg, distributed=dist.is_initialized())
val_dataloader, val_sampler = val_dataset.val_dataloader()

for j, data in enumerate(train_dataloader):
    invar = data[0].to(local_rank, dtype=torch.float32)
    outvar = data[1].to(local_rank, dtype=torch.float32)
```

其中，ERA5HDF5Datapipe构造参数包含4个：（params, distributed, output_steps=1, input_steps=1），params为config，distributed为是否开启分布式，可通过torch.distributed.is_initialized()获取，output_steps和input_steps为预测目标和输入的时间步数量，默认为1，即使用t时刻预测t+1时刻，部分模型需要2个时刻作为输入或者迭代预测多步；

该接口共返回4个参数：输入数据invar、输出数据outvar、余弦天顶角cos_zenith以及当前样本在一年中的时刻step_idx(后两个返回值仅用于部分模型)

可通过enumerate逐个获取dataloader内容，invar和outvar维度为:[batch, in/output_steps, channels, 721, 1440]，例如[1, 1, 20, 721, 1440]。



**该数据已经过均值-标准差的z-score标准化，无需再次执行类似归一化等操作**。

具体均值、标准差数值在/public/onestore/onedatasets/ERA5/newh5/stats/*.npy中，每个npy包含[1, N, 1, 1]维度的相应数值，N的具体顺序参考上层文件夹metadata.json中数据通道顺序。

##### 在超算互联网使用

数据集商品地址： https://www.scnet.cn/ui/mall/detail/goods?type=software&common1=DATA&id=1873234679967834114





## 生命信息

#### Alphafold3数据集

##### 数据集使用

数据集主要用于多序列比对搜索，其中内部集成了mmseqs库，可实现GPU搜索加速，。

官方默认的jackhmmer搜索

```
DB_DIRS="/public/onestore/onedatasets/alphafold3/public_databases/"
python run_alphafold.py \
    --json_path="$DIR/T1119.json"  \
    --output_dir=$output_dir \
    --run_data_pipeline=true \
    --db_dir "${DB_DIRS}" \
    --run_inference=false 

```

GPU加速版本MMseqs2搜索

```
DB_DIRS="/public/onestore/onedatasets/alphafold3/public_databases/"
MMSEQS_DB_DIRS="/public/onestore/onedatasets/alphafold3/mmseqsDB"
python run_alphafold.py \
    --json_path="$DIR/T1119.json"  \
    --output_dir=$output_dir \
    --run_data_pipeline=true \
    --db_dir "${DB_DIRS}" \
    --mmseqs_db_dir "${MMSEQS_DB_DIRS}" \
    --use_mmseqs=true \
    --use_mmseqs_gpu=true \
    --mmseqs_options="--num-iterations 1 --db-load-mode 2 -a --max-seqs 10000 --prefilter-mode 3" \
    --run_inference=false 
```



##### 在超算互联网使用

数据集地址（昆山）：

本地存储官方数据集地址：/data/share/data/alphafold3

共享存储官方数据集地址： /public/SothisAI/sharingCenter/data/alphafold3/database

共享存储MMseqs数据集：/public/SothisAI/sharingCenter/data/easyscience/MMseqsDB/GPUDB 

#### Protenix数据集

##### 在超算互联网使用

数据集地址（昆山）：

/public/SothisAI/sharingCenter/data/easyscience/protenix/

#### Genecorpus-30M数据集

数据集地址（昆山）：

/public/SothisAI/sharingCenter/data/easyscience/Genecorpus-30M/

## 流体仿真

#### DeepCFD管道流数据集

DeepCFD管道流数据集是用SimeFoam求解器模拟了1000多个实例的二维定常渠道绕过随机形状障碍物的数据集。对于每个实例，通过从随机形状生成器中对其进行采样来使用新的障碍网格。生成器基于五种不同的基本形状(圆形、正方形、前向三角形、后向三角形和菱形)创建障碍形状，方法是在给定的方向范围内随机移动用于构建这些形状的点。区域尺寸沿水流方向为260 mm，在垂直于水流方向为120 mm。网格单元的数量随所用形状的不同而不同，但基本单元大小约为1 mm时，平均单元数约为30,000个。边界条件保持不变，入口(左侧)径向速度为0.1m/S，出口(右侧)为零，顶部/底部和障碍墙为无滑移边界条件。此外，层流动态粘性设置为1×10^−4^m^2^/S。数据被保存为pickle格式，可以直接通过pickle.load读取数据集，然后通过下述方法构造dataloader：

```
x = pickle.load(open(options["model_input"], "rb"))
y = pickle.load(open(options["model_output"], "rb"))
indices = list(range(len(x)))
random.shuffle(indices)
x = x[indices]
y = y[indices]
x = torch.FloatTensor(x)
y = torch.FloatTensor(y)
train_data, test_data = split_tensors(x, y, ratio=0.7)
train_dataset, test_dataset = TensorDataset(*train_data), TensorDataset(*test_data)
train_loader = torch.utils.data.DataLoader(
    train_dataset,
    batch_size=batch_size,
    sampler=train_sampler,
    shuffle=(train_sampler is None),
)
for batch in train_loader:
    x, y = batch
    output = model(x)
```

该接口返回的x和y分别表示几何特征输入和流场物理量输出。x中包含3个通道，分别为障碍物表面符号距离函数，多标签流体区域通道和顶部/底部表面符号距离函数。y中也包含3个通道，分别为模拟得到的物理场：水平速度分量 Ux，垂直速度分量 Uy 和压力场 p。

下载：[DeepCFD data](https://zenodo.org/record/3666056/files/DeepCFD.zip?download=1)

#### CFDBench数据集

CFDBench 数据集中包括的四个流动问题，

- `cavity`: 顶盖驱动方腔流
- `tube`: 管道流动
- `dam`: 坝流
- `cylinder`: 圆柱扰流

对于每个问题，我们生成具有不同操作参数的流动，这是我们用来指三种条件的组合的术语：(1)边界BC，(2)流体物理性质(PROP)，和(3)场的几何形状(GEO)。每种运行参数对应一个子集。在每个子集中，相应的操作条件是变化的，而其他参数保持不变。数据使用npy文件存储，是NumPy 使用的标准二进制文件格式。每组数据下包含u.npy和v.npy以及一个json文件（用于描述这组数据对应的物理条件）

以自回归模型为例，onescience通过`onescience.utils.cfdbench.dataset.get_auto_dataset`接口提供数据读取，需要用户在传入的参数中指定data_name，数据路径和归一化参数。自回归模型在使用数据集时还需要指定时间步长delta_time。在主函数中，通过下述方法构造dataloader：

```
train_data, dev_data, test_data = get_auto_dataset(
    data_dir=data_dir,
    data_name=args.data_name,
    delta_time=args.delta_time,
    norm_props=bool(args.norm_props),
    norm_bc=bool(args.norm_bc),
    rank=dist.rank,
)
train_loader = DataLoader(
    train_data,
    batch_size=batch_size,
    collate_fn=collate_fn,
    sampler=sampler,
    shuffle=False,
    drop_last=True,
)
for step, batch in enumerate(train_loader):
    inputs = batch['inputs']        # 形状: [batch_size, 3, 64, 64]
    label = batch['label']          # 形状: [batch_size, 3, 64, 64]  
    case_params = batch['case_params']  # 形状: [batch_size, 5]
```

该接口返回的batch中，包含以下数据：输入流场 (inputs)：包含速度场合边界条件掩码；case_params: [batch_size, 5] - 案例物理参数(密度、粘度、入口速度、高度、宽度)；label: [batch_size, 3, 64, 64] - 目标流场(u, v, mask)。

在超算互联网使用： [商品详情](https://www.scnet.cn/ui/mall/detail/goods?type=software&common1=DATA&shopId=1846026866430099458&id=1871120393854332929&resource=DATA&keyword=PDEBench)

下载链接： [HuggingFace](https://huggingface.co/datasets/chen-yingfa/CFDBench)

#### Eagle无人机数据集：

Eagle数据集中模拟了一架二维无人机在具有不同地面轮廓的二维场景中飞行时产生的复杂气流。尽管场景的几何形状在变化，无人机的轨迹保持不变：无人机从场景中心起飞，并在靠近地面表面悬停。在飞行过程中，两个螺旋桨高速产生的气流相互作用，并与场景结构产生复杂的湍流。为了产生各种不同的模拟结果，我们通过对一定范围内随机采样的点进行插值，程序性地生成大量地面轮廓。插值阶数的选择会导致截然不同的地面轮廓，从而使每次模拟产生完全不同的结果。EAGLE 数据集包含三种主要的几何类型，根据插值方式不同分为：（i）阶梯型（Step）：表面点使用阶梯函数（零阶插值）连接，这会产生非常陡峭的角度，当无人机在阶梯上方悬停时，气流变化剧烈；（ii）三角型（Triangular）：表面点使用线性函数（一阶插值）连接，导致场景中不同位置出现许多小涡流；（iii）样条型（Spline）：表面点使用带平滑边界的样条函数连接，产生长且快速的气流尾迹，偶尔形成复杂的涡流结构。

onescience通过`onescience.datapipes.eagle,EagleDataset`接口提供数据读取，需要用户在训练脚本中设置相关参数，以GraphViT模型为例展示EAGLE数据获取方法：

```
train_dataset = EagleDataset(
    args.dataset_path,
    cluster_path=args.cluster_path,
    splits_path=args.splits_path,
    split="train",
    window_length=args.horizon_train,
    n_cluster=args.n_cluster,
    normalized=True,
)
train_dataloader = DataLoader(
    train_dataset,
    batch_size=args.batch_size,
    shuffle=True,
    num_workers=1,
    pin_memory=False,
    collate_fn=collate,
)
```

通过枚举逐个获取dataloader内容，数据维度及字段说明：

```
for i, x in enumerate(train_dataloader):
    mesh_pos = x["mesh_pos"].to(device)        # 网格节点位置 [batch, nodes, 2]
    edges = x["edges"].to(device).long()       # 边连接关系 [batch, edges, 2]  
    velocity = x["velocity"].to(device)        # 速度场 [batch, timesteps, nodes, 2]
    pressure = x["pressure"].to(device)        # 压力场 [batch, timesteps, nodes, 1]
    node_type = x["node_type"].to(device)      # 节点类型 [batch, nodes]
    mask = x["mask"].to(device)                # 有效掩码 [batch, timesteps, nodes]
    clusters = x["cluster"].to(device).long()  # 聚类分配 [batch, nodes]
    clusters_mask = x["cluster_mask"].to(device).long()  # 聚类掩码 [batch, clusters]
    
    # 组合状态变量
    state = torch.cat([velocity, pressure], dim=-1)  # [batch, timesteps, nodes, 3]
```



#### DeepMind的粒子物理数据集:

DeepMind的粒子物理数据集包含基于粒子的流体飞溅和反弹模拟在盒子或立方体内，而其他则使用沙子或粘稠物等材料。总共有17个数据集，其中一些如下：

| Datasets  | Num Particles | Num Time Steps | dt    | Ground Truth Simulator |
| --------- | ------------- | -------------- | ----- | ---------------------- |
| Water-3D  | 14k           | 800            | 5ms   | SPH                    |
| Water     | 2k            | 1000           | 2.5ms | MPM                    |
| WaterRamp | 2.5k          | 600            | 2.5ms | MPM                    |
| Sand      | 2k            | 320            | 2.5ms | MPM                    |
| Goop      | 1.9k          | 400            | 2.5ms | MPM                    |

onescience通过`onescience.datapipes.gnn.lagrangian_dataset.LagrangianDataset`接口提供数据读取。需要用户在conf/config.yaml文件中设置数据的路径并且通过+experiment参数读取experiment目录下对应的数据集config.yaml文件，在主函数中，通过下述方法构造dataloader以及获取数据：

```
self.dataset = instantiate(cfg.data.train)
self.dataloader = GraphDataLoader(
    self.dataset,
    **cfg.train.dataloader,
    use_ddp=self.dist.world_size > 1,
)
for graph in train_dataloader:
    graph = graph.to(device)
    pred_acc = model(graph.ndata["x"], graph.edata["x"], graph)
```

该接口返回的graph是一个DGL图对象，包含以下数据：

```
# graph参数的数据结构说明
graph = {
    # 节点数据 (ndata)
    'ndata': {
        'x': torch.Tensor,          # 节点输入特征 [总节点数, 节点特征维度]
        'y': torch.Tensor,          # 节点目标值 [总节点数, 输出维度] 
        'mask': torch.Tensor,       # 节点掩码 [总节点数, 1]
        'position': torch.Tensor,   # 当前位置 [总节点数, d]
        'velocity': torch.Tensor,   # 当前速度 [总节点数, d]
        'node_type': torch.Tensor,  # 节点类型 [总节点数, 6]
        'wall_features': torch.Tensor  # 壁面特征 [总节点数, 2*d]
    },
    
    # 边数据 (edata)  
    'edata': {
        'x': torch.Tensor,          # 边特征 [总边数, 边特征维度]
        'displacement': torch.Tensor, # 位移向量 [总边数, d]
        'distance': torch.Tensor    # 距离标量 [总边数, 1]
    },
    
    # 图结构信息
    'num_nodes': int,               # 节点总数
    'num_edges': int,               # 边总数
    'batch_size': int,              # 批次大小
    # ... 其他DGL图结构属性
}
```

下载：[DeepMind的粒子物理数据集](https://sites.google.com/view/learning-to-simulate)，也可以通过Lagrangian_MGN项目中的download_dataset.sh脚本下载

#### PDEBench数据集

PDEBench数据集包含基于不同偏微分方程（PDE）通过数值模拟生成的基准数据，具体包括一维平流方程、一维Burgers方程、一维和二维扩散反应方程、一维扩散吸附方程、一维、二维和三维可压缩Navier-Stokes方程、二维Darcy流动方程以及二维浅水方程。该数据集旨在推动科学机器学习（Scientific ML）研究领域的发展。数据通常以HDF5格式存储，数组的维度按照约定排列为[b, t, x1, ..., xd, v]，其中b表示批量大小（即样本数量），t表示时间维度，x1到xd表示空间维度，v表示通道数（即感兴趣的变量数量）。

以PDENNEval项目中的UNet模型为例，onescience通过onescience.utils.pdenneval.unet_utils.UNetDatasetSingle和UNetDatasetMult接口提供数据读取，需要在config.yaml文件中设置相关参数，在主函数中，通过下述方法构造数据集及获取数据：

```
train_data = UNetDatasetSingle(dataset_args["file_name"],
                               dataset_args["saved_folder"],
                               initial_step=args["initial_step"],
                               reduced_resolution=dataset_args["reduced_resolution"],
                               reduced_resolution_t=dataset_args["reduced_resolution_t"],
                               reduced_batch=dataset_args["reduced_batch"],
                               test_ratio=dataset_args["test_ratio"],
                               if_test=False)
train_loader = DataLoader(train_data, shuffle=True, **dataloader_args)  
```

数据接口返回的输入输出张量维度为：

- 输入x: `[batch_size, spatial_dims..., initial_step, variables]`
- 输出y: `[batch_size, spatial_dims..., total_steps, variables]`

例如：

- 1D问题：`[batch, grid_x, initial_step, 3]` → `[batch, grid_x, total_steps, 3]`
- 2D问题：`[batch, grid_x, grid_y, initial_step, 4]` → `[batch, grid_x, grid_y, total_steps, 4]`

不同PDE问题包含的物理变量：

| PDE类型    | 包含变量                                     |
| :--------- | :------------------------------------------- |
| 1D问题     | density(密度), pressure(压力), Vx(x方向速度) |
| 2D问题     | density, pressure, Vx, Vy                    |
| 3D问题     | density, pressure, Vx, Vy, Vz                |
| Darcy Flow | nu(粘性系数), pressure(压力)                 |

在超算互联网使用： [商品详情](https://www.scnet.cn/ui/mall/detail/goods?type=software&common1=DATA&shopId=1846026866430099458&id=1871120393854332929&resource=DATA&keyword=PDEBench)

下载链接： [PDEBench](https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi:10.18419/darus-2986) 

#### DeepMind涡激数据集

DeepMind涡激数据集包括 1000 个训练样本，100 个验证样本和 100 个测试样本，使用 COMSOL 在不规则二维三角网格上模拟得到，每个样本包含 600 个时间步长，步长大小为 0.01 秒。样本中气缸的尺寸和位置各异。因样本几何体不同，每个样本拥有独特网格，网格平均含 1885 个节点。模型支持输入不同节点数和边数的异构网格。

onescience通过`onescience.datapipes.gnn.vortex_shedding_dataset.VortexSheddingDataset`接口提供数据读取，需要在conf/config.yaml中配置相关参数：

```
data_dir: ./raw_dataset/cylinder_flow/cylinder_flow
batch_size: 1
num_training_samples: 400
num_training_time_steps: 300
num_dataloader_workers: 4
```

在主函数中，通过下述方法构造dataloader及获取数据：

```
# 实例化数据集
dataset = VortexSheddingDataset(
    name="vortex_shedding_train",
    data_dir=to_absolute_path(cfg.data_dir),
    split="train",
    num_samples=cfg.num_training_samples,
    num_steps=cfg.num_training_time_steps,
)

# 实例化数据加载器
dataloader = GraphDataLoader(
    dataset,
    batch_size=cfg.batch_size,
    shuffle=True,
    drop_last=True,
    pin_memory=True,
    use_ddp=dist.world_size > 1,
    num_workers=cfg.num_dataloader_workers,
)

# 遍历数据
for graph in dataloader:
    graph = graph.to(device)
    # 获取节点特征和标签
    node_features = graph.ndata["x"]  # 输入特征 [batch_size, num_nodes, 6]
    node_labels = graph.ndata["y"]    # 输出标签 [batch_size, num_nodes, 3]
    edge_features = graph.edata["x"]  # 边特征 [batch_size, num_edges, 3]
```

数据格式说明：

- 节点特征 `graph.ndata["x"]`：维度为 `[batch_size, num_nodes, 6]`
  - 前2维：时间步t的速度分量 (u_t, v_t)
  - 后4维：节点类型独热编码（内点、无滑移边界、入口、出口）
- 边特征 `graph.edata["x"]`：维度为 `[batch_size, num_edges, 3]`
  - 相对x、y距离
  - 相对距离向量的L2范数
- 输出标签 `graph.ndata["y"]`：维度为 `[batch_size, num_nodes, 3]`
  - 时间步t+1的速度分量 (u_{t+1}, v_{t+1})
  - 压力 p_{t+1}

下载：通过Vortex_shedding_mgn项目中的download_dataset.sh脚本下载

#### AirfRANS 数据集

AirfRANS 数据集是一组针对二维翼型在亚音速飞行状态下，求解不可压缩雷诺平均Navier-Stokes方程的数值模拟数据集合。

数据集规模：包含多个翼型在不同工况下的完整流场数据，每个样本包含：

- 翼型表面和周围流场的网格点坐标
- 速度场（v_x, v_y）
- 压力场（p）
- 湍流粘度（ν_t）

数据格式：使用PyTorch Geometric的Data格式存储，包含以下关键属性：

- `pos`: 节点坐标 [n_nodes, 2]
- `x`: 节点输入特征 [n_nodes, feature_dim]
- `y`: 节点输出标签 [n_nodes, 4] (v_x, v_y, p, ν_t)
- `surf`: 表面节点标记 [n_nodes]
- `edge_index`: 图连接关系 [2, n_edges]

通过 `onescience.datapipes.transolver.dataset.get_airfoildatalist` 接口提供数据读取，需要在代码中设置数据路径和任务类型，以此选择完整数据训练/稀缺数据训练/分布外雷诺数测试/分布外攻角测试。以Transolver-Airfoil-Design项目为例，在主函数中，通过下述方法构造数据集及获取数据：

```
with open(osp.join(args.data_path, 'manifest.json'), 'r') as f:
    manifest = json.load(f)

manifest_train = manifest[args.task + '_train']
test_dataset = manifest[args.task + '_test'] if args.task != 'scarce' else manifest['full_test']
n = int(.1 * len(manifest_train))
train_dataset = manifest_train[:-n]
val_dataset = manifest_train[-n:]

# 数据预处理和归一化
train_dataset, coef_norm = get_airfoildatalist(
    train_dataset, 
    norm=True, 
    sample=None, 
    data_path=args.data_path
)
train_dataset_sampled = []

for data in train_dataset:
    data_sampled = data.clone()
    idx = random.sample(range(data_sampled.x.size(0)), hparams['subsampling'])
    idx = torch.tensor(idx)

    data_sampled.pos = data_sampled.pos[idx]
    data_sampled.x = data_sampled.x[idx]
    data_sampled.y = data_sampled.y[idx]
    data_sampled.surf = data_sampled.surf[idx]

    if name_mod != 'PointNet' and name_mod != 'MLP':
        data_sampled.edge_index = nng.radius_graph(x=data_sampled.pos.to(device), r=hparams['r'], loop=True,
                                                   max_num_neighbors=int(hparams['max_neighbors'])).cpu()

    train_dataset_sampled.append(data_sampled)
train_loader = DataLoader(
    train_dataset_sampled,
    batch_size=hparams['batch_size'],
    sampler=None, 
    shuffle=True,
    drop_last=True,
    num_workers=num_workers
)

for data in train_loader:
    data = data.to(device)
    # 模型前向传播
    out = model(data)
    # 数据维度说明：
    # data.pos: [batch_size * n_nodes, 2] 节点坐标
    # data.x: [batch_size * n_nodes, feature_dim] 输入特征
    # data.y: [batch_size * n_nodes, 4] 输出标签 (v_x, v_y, p, ν_t)
    # data.surf: [batch_size * n_nodes] 表面节点布尔掩码
```

下载：可以通过此[链接](https://data.isir.upmc.fr/extrality/NeurIPS_2022/Dataset.zip)直接下载（9.3GB），可以通过此通过此[链接](https://airfrans.readthedocs.io/en/latest/notes/introduction.html)查看数据集的一些描述。

#### Shape-Net Car数据集

该数据集生成了889个不同汽车形状的样本，用于模拟72公里/小时的行驶情况，将整个空间离散为包含32,186个网格点的非结构化网格，并记录了汽车周围的空气流动及车表面的压力。每个样本的输入网格经过预处理，结合了网格点位置、有符号距离函数和法向量。模型训练目标是预测每个点的速度和压力值，进而基于这些估计的物理场计算阻力系数。

onescience通过`onescience.datapipes.transolver.load_dataset.load_train_val_fold`和`onescience.datapipes.transolver.dataset.GraphDataset`接口提供数据读取，以Transolver-Car-Design项目中，

```
train_data, val_data, coef_norm = load_train_val_fold(
    args, preprocessed=args.preprocessed, dist=dist
)
train_ds = GraphDataset(train_data, use_cfd_mesh=args.cfd_mesh, r=args.r)
val_ds = GraphDataset(val_data, use_cfd_mesh=args.cfd_mesh, r=args.r)

train_loader = DataLoader(
    train_dataset,
    batch_size=hparams["batch_size"],
    sampler=train_sampler,
    shuffle=shuffle_flag,
    drop_last=True,
    num_workers=num_workers,
)
for cfd_data, geom in train_loader:
    cfd_data = cfd_data.to(device)
    geom = geom.to(device)
    out = model((cfd_data, geom))
    targets = cfd_data.y
```

其中，GraphDataset构造参数包含3个：(data, use_cfd_mesh=False, r=0.2)，data为加载的CFD数据，use_cfd_mesh为是否使用CFD网格信息，r为图神经网络邻域范围的半径参数；

`cfd_data`是一个PyTorch Geometric的`Data`对象，包含以下关键属性：

```
cfd_data.x          # 节点特征 [num_nodes, feature_dim]
cfd_data.edge_index # 边连接关系 [2, num_edges]  
cfd_data.y          # 目标物理场 [num_nodes, 4] - 速度场(3维) + 压力场(1维)
cfd_data.surf       # 表面节点索引 [num_surface_nodes] - 用于计算表面压力损失
cfd_data.pos        # 节点坐标 [num_nodes, 3] - 空间位置(x,y,z)
```

具体维度说明：

- 节点特征维度：7维（空间坐标 + 法向量 + 边界类型）
- 物理场输出维度：4维（3维速度场 + 1维压力场）
- 表面节点：汽车几何表面的网格点，用于专门计算压力相关损失

geom包含汽车几何的补充信息，具体可能包括：

```
geom.vertices      # 几何顶点坐标
geom.faces         # 几何面片连接关系  
geom.normals       # 表面法向量
geom.boundary_mask # 边界条件标识
```

下载：原始数据可以此处[[下载]](http://www.nobuyuki-umetani.com/publication/mlcfd_data.zip)，由[Nobuyuki Umetani](https://dl.acm.org/doi/abs/10.1145/3197517.3201325)提供。

## 材料化学

#### MPtrj 数据集：

MPtrj (Materials Project Trajectory)，它包含了通过密度泛函理论 (DFT) 计算得到的大量原子结构及其对应的能量和力。这些数据覆盖了广泛的化学体系，旨在训练能够精确预测原子间相互作用的机器学习势函数模型。数据通常被保存为ASE (Atomistic Simulation Environment) 可读的扩展`.xyz`格式，通过我们的数据处理流程，可以方便地将其转换为适用于图神经网络的格式，并最终构造`DataLoader`用于模型训练。

```
# 导入MACE核心的数据处理类
from onescience.models.mace.data import AtomicData, AtomicNumberTable

# 1. 从.xyz文件加载原始原子结构列表
all_configs = read("path/to/mptrj_dataset.xyz", index=":")

# 2. 定义数据转换所需的参数
# z_table: 包含数据集中所有元素原子序数的查找表
z_table = AtomicNumberTable(zs=[1, 8, 14, 22, ...]) 
# cutoff_radius: 构建原子邻居图的截断半径 (单位: 埃)
cutoff_radius = 5.0

# 3. 将每个原子结构转换为MACE的图数据格式，形成数据集
dataset = [
    AtomicData.from_config(config=c, z_table=z_table, cutoff=cutoff_radius)
    for c in all_configs
]

# 4. 使用PyTorch Geometric构建DataLoader
train_loader = DataLoader(
    dataset=dataset,
    batch_size=16,
    shuffle=True
)
```

##### 在超算互联网使用

数据集商品地址：[商品详情](https://www.scnet.cn/ui/mall/detail/goods?type=software&shopId=1846026866430099458&common1=DATA&id=1874005786533146625&resource=DATA&keyword=MPtrj) 

#### OC20数据集：

新一代体验区平台： 数据集地址： /public/onestore/onedatasets

#### Omat数据集：

新一代体验区平台： 数据集地址： /public/onestore/onedatasets

#### Omol数据集:

新一代体验区平台： 数据集地址： /public/onestore/onedatasets

#### OMC数据集：

新一代体验区平台： 数据集地址： /public/onestore/onedatasets

#### ODAC数据集：

新一代体验区平台： 数据集地址： /public/onestore/onedatasets

上述所说的OC20、OMAT、Omol、OMC、ODAC等数据集数据读取和预处理的核心接口是 `onescience.datapipes.uma.mt_concat_dataset.create_concat_dataset` 函数。该函数根据 `.yaml` 配置文件中提供的路径和参数，加载一个或多个数据集，并根据多任务（Multi-Task）采样策略将它们整合成一个单一的数据集对象。

随后，框架使用这个创建好的数据集对象，并结合配置文件中定义的其他组件（如批次采样器和整理函数），通过 `onescience.models.UMA.components.common.dataloader_builder.get_dataloader` 接口来构造最终的 `DataLoader`

```
# 通过Hydra来解析YAML配置并实例化对象
# with hydra.initialize(config_path=".", version_base=None):
#     cfg = hydra.compose(config_name="your_uma_config_name")

# 1. 数据读取：通过Hydra实例化配置文件中的'train_dataset'模块
# 这一步会调用 _target_ 指向的 onescience.datapipes.uma.mt_concat_dataset.create_concat_dataset
# 函数，完成所有数据的加载、预处理和拼接。
train_data = hydra.utils.instantiate(cfg.train_dataset)


# 2. 构造DataLoader：通过Hydra实例化'train_dataloader'模块
# 该模块会自动接收上面创建的数据集，并组合其他组件，完成DataLoader的创建
train_loader = hydra.utils.instantiate(cfg.train_dataloader)


# 3. 在训练循环中迭代数据批次
for step, batch in enumerate(train_loader):
    # 'batch' 是一个字典，包含了输入特征和多个任务的标签
    inputs = batch['graph']       # 形状: [torch_geometric.data.Batch]
    energy_label = batch['energy']    # 形状: [batch_size]
    forces_label = batch['forces']    # 形状: [n_atoms_in_batch, 3]
```



# Benchmark

## 地球科学 

## 生命科学 

## 流体仿真

下面介绍CFD_Benchmark中部分数据集的基本情况以及测试效果：

| **airfoil** | **darcy** | **elasticity** | **ns** | **pipe** | **plasticity** | Shape-Net Car |
| ----------- | --------- | :------------- | ------ | -------- | -------------- | ------------- |
| 翼型        | 达西流    | 弹性力学       | 湍流   | 管道流   | 塑性力学       | 汽车风阻      |
| 2D          | 2D        | 2D             | 2D     | 2D       | 2D             | 3D            |
| 结构        | 结构      | 非结构         | 结构   | 结构     | 非结构         | 非结构        |
| 稳态        | 稳态      | 稳态           | 瞬态   | 稳态     | 瞬态           | 稳态          |
| /           | /         | /              | 自回归 | /        | 非自回归       | /             |

**Airfoil数据集**

该数据集是基于机翼轮廓形状估计马赫数，输入的形状被离散化为尺寸为221 × 51的结构化网格，输出为每个网格点对应的马赫数（Li 等，2022）。这里所有的形状均由美国国家航空咨询委员会（NACA）提供的 NACA-0012 机翼轮廓案例变形而来。训练数据包含1000个不同机翼设计的样本，另有200个样本用于测试。数据集出处：https://arxiv.org/abs/2207.05209

|                      | 平均相对误差 | 平均绝对误差   | MSE            | MAE         | MaxAE       | R2 Score    |
| -------------------- | ------------ | -------------- | -------------- | ----------- | ----------- | ----------- |
| F_FNO                | 0.02448      | 1.9094e-04     | 4.7387e-04     | 0.00864     | 0.34668     | 0.97201     |
| FNO                  | **0.00553**  | **4.3221e-05** | **3.3683e-05** | 0.00159     | 0.11220     | 0.99834     |
| Galerkin_Transformer | 0.00679      | 5.3091e-05     | 4.6634e-05     | 0.00190     | 0.15107     | 0.99763     |
| Factformer           | 0.00711      | 5.5503e-05     | 4.6782e-05     | 0.00260     | 0.13026     | 0.99754     |
| GNOT                 | 0.01392      | 1.0878e-04     | 2.2290e-04     | 0.00427     | 0.25768     | 0.98982     |
| LSM                  | 0.00556      | 4.3541e-05     | 3.4966e-05     | 0.00146     | 0.11023     | **0.99839** |
| MWT                  | 0.03625      | 2.8295e-04     | 9.9315e-04     | 0.01391     | 0.43183     | 0.94714     |
| ONO                  | 0.00623      | 4.8678e-05     | 3.5450e-05     | 0.00224     | **0.10568** | 0.99809     |
| Swin                 | 0.03883      | 3.0324e-04     | 1.2805e-03     | 0.01031     | 0.61187     | 0.93558     |
| Transformer          | 0.00561      | 4.3877e-05     | 4.1194e-05     | **0.00139** | 0.12214     | 0.99821     |
| Transolver           | 0.00565      | 4.4191e-05     | 3.5246e-05     | 0.00169     | 0.11953     | 0.99830     |
| U_FNO                | 0.00699      | 5.4665e-05     | 5.2863e-05     | 0.00203     | 0.13702     | 0.99742     |
| U_Net                | 0.00723      | 5.6540e-05     | 5.5036e-05     | 0.00210     | 0.13220     | 0.99738     |
| U_NO                 | 0.00803      | 6.2673e-05     | 5.7248e-05     | 0.00247     | 0.15112     | 0.99690     |
| GFNO                 | 0.01717      | 1.3393e-04     | 2.3187e-04     | 7.0857e-03  | 2.5277e-01  | 0.98644     |

**Darcy数据集**

该基准任务旨在模拟流体通过多孔介质的流动过程（Li 等，2021）。在实验中，该过程被离散化为一个421 × 421的规则网格。随后，我们将数据下采样至85 × 85的分辨率用于主要实验。模型的输入为多孔介质的结构，输出为每个网格点的流体压力。训练使用1000个样本，测试则生成了200个样本，不同案例包含不同的介质结构。数据集出处：https://arxiv.org/pdf/2010.08895

|                      | 平均相对误差 | 平均绝对误差   | MSE            | MAE            | MaxAE          | R2 Score    |
| -------------------- | ------------ | -------------- | -------------- | -------------- | -------------- | ----------- |
| F_FNO                | 0.01213      | 9.7064e-07     | 8.3414e-09     | 6.0105e-05     | 4.2256e-04     | 0.99942     |
| FNO                  | 0.01030      | 8.3264e-07     | 7.9870e-09     | 5.3256e-05     | 4.0348e-04     | 0.99947     |
| Galerkin_Transformer | 0.01952      | 1.5564e-06     | 2.0683e-08     | 8.2900e-05     | 9.4890e-04     | 0.99856     |
| Factformer           | **0.00459**  | **3.6664e-07** | **1.1317e-09** | **2.1331e-05** | 2.5001e-04     | **0.99992** |
| GNOT                 | 0.05163      | 4.1094e-06     | 1.4359e-07     | 2.3398e-04     | 1.7408e-03     | 0.99013     |
| LSM                  | 0.00674      | 5.4678e-07     | 2.9929e-09     | 3.3361e-05     | 2.6206e-04     | 0.99980     |
| MWT                  | 0.01114      | 8.9088e-07     | 7.1258e-09     | 5.6610e-05     | 3.9732e-04     | 0.99951     |
| ONO                  | 0.00765      | 6.1204e-07     | 3.3092e-09     | 3.6213e-05     | 3.9630e-04     | 0.99977     |
| Swin                 | 0.03720      | 2.9626e-06     | 8.6947e-08     | 1.8212e-04     | 7.2471e-04     | 0.99396     |
| Transformer          | 0.00476      | 3.7906e-07     | 1.1976e-09     | 2.2677e-05     | 2.5048e-04     | 0.99991     |
| Transolver           | 0.00511      | 4.0953e-07     | 1.4957e-09     | 2.4628e-05     | **2.4057e-04** | 0.99989     |
| U_FNO                | 0.00668      | 5.4302e-07     | 3.4078e-09     | 3.4566e-05     | 2.6348e-04     | 0.99977     |
| U_Net                | 0.00721      | 5.8745e-07     | 4.0360e-09     | 3.7172e-05     | 2.4393e-04     | 0.99974     |
| U_NO                 | 0.01222      | 9.8833e-07     | 1.1097e-08     | 6.4903e-05     | 3.5323e-04     | 0.99927     |
| GFNO                 | 0.01368      | 1.1139e-06     | 1.2845e-08     | 6.6363e-05     | 5.9297e-04     | 0.99923     |

**Elasticity数据集**

该基准任务旨在基于材料结构估计弹性材料的内部应力，该结构被离散为972个点（Li 等，2022）。对于每个案例，输入为形状为972 × 2的张量，包含每个离散点的二维位置；输出为每个点的应力，形状为972 × 1。实验中，生成了1000个不同结构的样本用于训练，另有200个样本用于测试。数据集出处：https://arxiv.org/abs/2207.05209

|                      | 平均相对误差 | 平均绝对误差   | MSE            | MAE            | MaxAE          | R2 Score    |
| -------------------- | ------------ | -------------- | -------------- | -------------- | -------------- | ----------- |
| F_FNO                | 0.03250      | 2.3215e-01     | 5.7612e+01     | 4.8860e+00     | 5.2159e+01     | 0.99622     |
| FNO                  | 0.08846      | 6.3324e-01     | 4.1520e+02     | 1.3055e+01     | 1.7592e+02     | 0.97311     |
| Galerkin_Transformer | 0.02365      | 1.6932e-01     | 3.0409e+01     | 3.7049e+00     | **3.0344e+01** | 0.99802     |
| GNOT                 | 0.04662      | 3.3403e-01     | 1.1707e+02     | 7.2688e+00     | 6.0058e+01     | 0.99241     |
| LSM                  | **0.02128**  | **1.5239e-01** | **2.6286e+01** | **3.1587e+00** | 3.3890e+01     | **0.99831** |
| MWT                  | 0.10127      | 7.2299e-01     | 5.2828e+02     | 1.4558e+01     | 1.7848e+02     | 0.96511     |
| ONO                  | 0.03298      | 2.3563e-01     | 5.8745e+01     | 5.3340e+00     | 4.1986e+01     | 0.99614     |
| Transformer          | 0.02423      | 1.7371e-01     | 3.1655e+01     | 3.6574e+00     | 3.3287e+01     | 0.99795     |
| Transolver           | 0.02346      | 1.6822e-01     | 2.9940e+01     | 3.5499e+00     | 3.1915e+01     | 0.99807     |
| U_Net                | 0.05368      | 3.8369e-01     | 1.5307e+02     | 7.8813e+00     | 1.0373e+02     | 0.98997     |
| U_NO                 | 0.03309      | 2.3716e-01     | 6.2633e+01     | 4.8620e+00     | 5.5486e+01     | 0.99598     |

**Navier-Stokes数据集**

该基准是对单位环面上的不可压缩粘性流进行建模，其中流体密度为常数，粘度设为10−5（Li等人，2021年）的报告。流场采用64 × 64规则网格离散。任务是根据过去10个步骤中的观察结果预测接下来10个步骤中的流体。生成1000个不同初始条件的流体用于训练，并使用200个新样本进行测试。数据集出处：https://arxiv.org/pdf/2010.08895

|                      | 平均相对误差 | 平均绝对误差   | MSE         | MAE         | MaxAE       | R2 Score    |
| -------------------- | ------------ | -------------- | ----------- | ----------- | ----------- | ----------- |
| F_FNO                | 0.29407      | 3.9699e-03     | 0.65710     | 0.59748     | 3.53679     | 0.69141     |
| FNO                  | 0.16451      | 2.0255e-03     | 0.17632     | 0.28149     | 2.81499     | 0.91604     |
| Galerkin_Transformer | **0.09538**  | **6.8457e-04** | 0.02342     | **0.07334** | **1.89335** | **0.98878** |
| Factformer           | 0.09916      | 7.1242e-04     | **0.02302** | 0.07517     | 1.99541     | 0.98902     |
| GNOT                 | 0.25489      | 1.8312e-03     | 0.15274     | 0.21815     | 3.27807     | 0.92732     |
| LSM                  | 0.15962      | 1.1459e-03     | 0.06051     | 0.14094     | 2.44767     | 0.97111     |
| MWT                  | 0.30797      | 2.2119e-03     | 0.21286     | 0.27887     | 3.53696     | 0.89842     |
| ONO                  | 0.35916      | 2.0589e-03     | 0.28226     | 0.36002     | 3.54412     | 0.86595     |
| Swin                 | 0.24284      | 1.7439e-03     | 0.13514     | 0.17644     | 3.44656     | 0.93553     |
| Transformer          | 0.31348      | 2.2539e-03     | 0.21612     | 0.28036     | 3.52553     | 0.89743     |
| Transolver           | 0.10423      | 7.5140e-04     | 0.02514     | 0.07666     | 2.05080     | 0.98816     |
| U_FNO                | 0.19368      | 1.3904e-03     | 0.08842     | 0.16725     | 2.90799     | 0.95777     |
| U_Net                | 0.19479      | 1.4002e-03     | 0.08605     | 0.14721     | 3.04646     | 0.95906     |
| U_NO                 | 0.47306      | 3.4073e-03     | 0.48259     | 0.51378     | 3.35759     | 0.77251     |
| DeepONet             | 0.81562      | 5.8604e-03     | 1.42318     | 0.82379     | 4.31227     | 0.32245     |

**Pipe数据集**

该基准任务旨在基于管道结构估计水平流体速度（Li 等，2022）。每个案例将管道离散为尺寸为129 × 129的结构化网格。因此，对于每个案例，输入张量的形状为129 × 129 × 2，包含每个离散网格点的位置；输出为每个点的速度值，形状为129 × 129 × 1。训练使用了1000个不同管道形状的样本，测试使用了200个新样本，这些样本通过控制管道的中心线生成。数据集出处：https://arxiv.org/abs/2207.05209

|                      | 平均相对误差 | 平均绝对误差   | MSE            | MAE            | MaxAE          | R2 Score    |
| -------------------- | ------------ | -------------- | -------------- | -------------- | -------------- | ----------- |
| F_FNO                | 0.00804      | 1.1555e-05     | 9.2562e-06     | 5.4132e-04     | 3.5825e-02     | 0.99870     |
| FNO                  | 0.00845      | 1.2133e-05     | 9.8344e-06     | 4.7809e-04     | 3.3721e-02     | 0.99859     |
| Galerkin_Transformer | 0.00735      | **1.0558e-05** | 6.1215e-06     | 6.5048e-04     | 3.1182e-02     | 0.99913     |
| Factformer           | **0.00413**  | 2.9291e-05     | **2.5293e-06** | 3.8886e-04     | 4.9269e-03     | **0.99963** |
| GNOT                 | 0.00453      | 6.5117e-06     | 3.1819e-06     | 3.4872e-04     | **1.6344e-02** | 0.99954     |
| LSM                  | 0.00779      | 1.1181e-05     | 9.6816e-06     | 4.9726e-04     | 3.2426e-02     | 0.99863     |
| MWT                  | 0.01839      | 2.6370e-05     | 1.8940e-05     | 2.0300e-03     | 5.1535e-02     | 0.99731     |
| ONO                  | 0.00494      | 7.0968e-06     | 5.1532e-06     | 3.1723e-04     | 3.0196e-02     | 0.99927     |
| Swin                 | 0.12058      | 1.7265e-04     | 5.3982e-04     | 1.0160e-02     | 1.3718e-01     | 0.92077     |
| Transformer          | 0.00523      | 7.5195e-06     | 4.3488e-06     | 4.2550e-04     | 1.8666e-02     | 0.99938     |
| Transolver           | 0.00490      | 7.0382e-06     | 5.6765e-06     | **2.8605e-04** | 1.8043e-02     | 0.99919     |
| U_FNO                | 0.00590      | 8.4800e-06     | 6.4318e-06     | 3.1487e-04     | 2.5095e-02     | 0.99909     |
| U_Net                | 0.00608      | 8.7346e-06     | 5.9899e-06     | 3.9329e-04     | 2.2784e-02     | 0.99914     |
| U_NO                 | 0.01070      | 1.5365e-05     | 1.2100e-05     | 7.1819e-04     | 3.7753e-02     | 0.99829     |
| GFNO                 | 0.00757      | 1.0860e-05     | 6.0685e-06     | 6.3419e-04     | 3.0556e-02     | 0.99912     |

**Plasticity数据集**

该基准任务旨在预测塑性材料在任意形状冲模从上方冲击下的未来变形情况（Li 等，2022）。对于每个案例，输入为冲模的形状，该形状被离散为结构化网格，并记录为形状为101 × 31的张量。输出为未来20个时间步中每个网格点的变形情况，即形状为20 × 101 × 31 × 4的张量，包含四个方向的变形数据。实验中，使用900个不同冲模形状的样本进行模型训练，另有80个新样本用于测试。数据集出处：https://arxiv.org/abs/2207.05209

|                      | 平均相对误差 | 平均绝对误差   | MSE            | MAE            | MaxAE          | R2 Score    |
| -------------------- | ------------ | -------------- | -------------- | -------------- | -------------- | ----------- |
| F_FNO                | 0.00736      | 2.2045e-04     | 1.3694e-02     | 7.1258e-02     | 8.1938e-01     | 0.99993     |
| FNO                  | 0.02594      | 7.7657e-04     | 1.5815e-01     | 2.7129e-01     | 2.8021e+00     | 0.99922     |
| Galerkin_Transformer | 0.00121      | 3.6454e-05     | 3.4193e-04     | 8.3075e-03     | 2.7571e-01     | 0.99999     |
| Factformer           | 0.00160      | 4.8108e-05     | 6.1099e-04     | 1.3496e-02     | 3.0315e-01     | 0.99999     |
| GNOT                 | 0.04406      | 1.3216e-03     | 5.0710e-01     | 3.4395e-01     | 5.5444e+00     | 0.99753     |
| LSM                  | **0.00081**  | **2.4520e-05** | **1.5360e-04** | **7.0175e-03** | **1.8242e-01** | **0.99999** |
| MWT                  | 0.00725      | 2.1743e-04     | 1.2755e-02     | 7.2569e-02     | 9.4552e-01     | 0.99993     |
| ONO                  | 0.00525      | 1.5746e-04     | 6.4310e-03     | 5.1208e-02     | 8.3485e-01     | 0.99996     |
| Swin                 | 0.00387      | 1.1598e-04     | 3.5835e-03     | 3.6612e-02     | 5.6398e-01     | 0.99998     |
| Transformer          | 0.00253      | 7.5890e-05     | 1.4898e-03     | 2.3325e-02     | 4.2706e-0      | 0.99999     |
| Transolver           | 0.00293      | 8.8021e-05     | 2.0683e-03     | 2.7429e-02     | 4.5207e-01     | 0.99999     |
| U_FNO                | 0.00163      | 4.9065e-05     | 6.1307e-04     | 1.4908e-02     | 3.0670e-01     | 0.99999     |
| U_Net                | 0.00134      | 4.0184e-05     | 4.1012e-04     | 1.1895e-02     | 2.7357e-01     | 0.99999     |
| U_NO                 | 0.00336      | 1.0085e-04     | 2.5927e-03     | 3.3691e-02     | 7.3889e-01     | 0.99998     |
| DeepONet             | 0.03498      | 1.0493e-03     | 3.5715e-01     | 2.8196e-01     | 3.7459e+0      | 0.99826     |

**Shape-Net Car数据集**

该基准任务聚焦于驾驶汽车的阻力系数估计，这对于汽车设计至关重要。总体上，生成了889个不同汽车形状的样本，用于模拟72公里/小时的行驶情况（Umetani & Bickel，2018），汽车形状来自 ShapeNet（Chang 等，2015）中的“car”类别。具体而言，他们将整个空间离散为包含32,186个网格点的非结构化网格，并记录了汽车周围的空气流动及车表面的压力。这里我们遵循3D-GeoCA（Deng 等，2024）的实验设置，使用789个样本进行训练，另外100个样本用于测试。每个样本的输入网格经过预处理，结合了网格点位置、有符号距离函数和法向量。模型训练目标是预测每个点的速度和压力值，进而基于这些估计的物理场计算阻力系数。数据集出处：https://doi.org/10.1145/3197517.3201325

|            | Spearman秩相关系数 | c_d(风阻系数相关系数) | 压力相对L2误差 | 速度相对L2误差 | 压力场RMSE  | 速度场RMSE  | 推理速度 |
| ---------- | ------------------ | --------------------- | -------------- | -------------- | ----------- | ----------- | -------- |
| GNOT       | 0.93609            | 0.03384               | 0.12899        | 0.03877        | 8.27228     | 0.4321139   | 0.09296  |
| GraphSAGE  | 0.98052            | 0.02008               | 0.090894       | 0.03333        | 5.79215     | 0.37360     | 0.07221  |
| GraphUNet  | 0.96691            | 0.02440               | 0.11471        | 0.05086        | 7.13159     | 0.55302     | 0.12130  |
| PointNet   | 0.96090            | 0.024543              | 0.10975        | 0.04338        | 6.86231     | 0.47397     | 0.00412  |
| Transolver | **0.98813**        | **0.01465**           | **0.08005**    | **0.02192**    | **5.06807** | **0.25231** | 0.07753  |
| MGN        | 0.97914            | 0.01800               | 0.080930       | 0.03460        | 5.18513     | 0.39699     | 0.08490  |
| RegDGCNN   | 0.73060            | 0.11049               | 0.15922        | 0.08477        | 10.16788    | 1.01780     | 0.14148  |

注：CFD_benchmark项目中还存在其他数据集，部分数据集针对部分模型还未充分适配与测试，上面中仅截取部分数据集上的测试效果。

## 材料化学



# 实用模型结构

## adapter

adapter定义在onescience/models/utils/adapter.py中

```python
import torch.nn as nn

class adapter(nn.Module):
    '''
    LLM训练中常见的模型结构，用于微调额外的参数，相比全量微调减少训练参数量
    hiddize_size表示数据维度
    adapter_size表示投影层维度
    '''
    def __init__(self, hidden_size, adapter_size=16):
        super(Adapter, self).__init__()
        self.down_proj = nn.Linear(hidden_size, adapter_size) 
        self.up_proj = nn.Linear(adapter_size, hidden_size)  

    def forward(self, x):
        return self.up_proj(F.relu(self.down_proj(x))) + x    

```

给模型增加adapter结构可以在不改变tensor维度的情况下增加网络的非线性表达能力，用于后训练时相比于全量微调显著减少模型训练参数量，Onescience中集成了这样的模块，如果想使用这样的结构，仅仅需要导入即可方便插入。

```python
import torch
import torch.nn as nn
from onescience.models.utils import adapter

class SimpleModel(nn.Module):
    def __init__(self, input_dim, output_dim):
        super(SimpleModel, self).__init__()
        self.origin_model = nn.Linear(input_dim, output_dim)
        self.adapter = adapter(output_dim)
    
    def forward(self, x):
        x = self.origin_model(x)
        x = x + self.adapter(x)
        return x
```

## ConvBlock

`ConvBlock` 是一个灵活的二维卷积模块，集成了卷积、归一化、激活与残差结构。
 它支持上采样、普通卷积和下采样三种模式，可根据输入参数自动选择对应的卷积操作。
 该模块的设计在特征提取与空间分辨率变换之间保持平衡，常用于编码器、解码器或多尺度特征融合结构中。

```python
class ConvBlock(nn.Module):
    """
    Conv2d block
    Args:
        in_chans (int): Number of input channels.
        out_chans (int): Number of output channels.
        num_groups (int): Number of groups to separate the channels into for group normalization.
        num_residuals (int, optinal): Number of Conv2d operator. Default: 2
        upsample (int, optinal): 1: Upsample, 0: Conv, -1: Downsample. Default: 0
    """

    def __init__(self, in_chans, out_chans, num_groups, num_residuals=2, upsample=0):
        super().__init__()
        if upsample == 1:
            self.conv = nn.ConvTranspose2d(in_chans, out_chans, kernel_size=2, stride=2)
        elif upsample == -1:
            self.conv = nn.Conv2d(
                in_chans, out_chans, kernel_size=(3, 3), stride=2, padding=1
            )
        elif upsample == 0:
            self.conv = nn.Conv2d(
                in_chans, out_chans, kernel_size=(3, 3), stride=1, padding=1
            )

        blk = []
        for i in range(num_residuals):
            blk.append(
                nn.Conv2d(out_chans, out_chans, kernel_size=3, stride=1, padding=1)
            )
            blk.append(nn.GroupNorm(num_groups, out_chans))
            blk.append(nn.SiLU())

        self.b = nn.Sequential(*blk)

    def forward(self, x):
        x = self.conv(x)
        x_skip = x
        x = self.b(x)
        return x + x_skip
```

在onescience使用ConvBlock的方法为

```python
import torch
import torch.nn as nn
from onescience.models.layers import ConvBlock

# 假设 ConvBlock 已经定义好
class SimpleConvNet(nn.Module):
    def __init__(self):
        super().__init__()
        self.block1 = ConvBlock(in_chans=3, out_chans=64, num_groups=8)
        self.block2 = ConvBlock(in_chans=64, out_chans=128, num_groups=8, upsample=-1)
        self.pool = nn.AdaptiveAvgPool2d((1, 1))
        self.fc = nn.Linear(128, 10) 

    def forward(self, x):
        x = self.block1(x)
        x = self.block2(x)
        x = self.pool(x)
        x = torch.flatten(x, 1)
        x = self.fc(x)
        return x
```

## MLP

该 `Mlp` 模块实现了一个两层全连接的前馈神经网络结构，包含线性变换、激活函数（默认 GELU）以及 dropout 操作，用于特征的非线性映射与增强。它通常作为 Transformer 或卷积神经网络中的基础组成单元，用于在特征空间中进行信息融合与表达能力提升。


```python
import torch
from torch import nn


class Mlp(nn.Module):
    def __init__(
        self,
        in_features,
        hidden_features=None,
        out_features=None,
        act_layer=nn.GELU,
        drop=0.0,
    ):
        super().__init__()
        out_features = out_features or in_features
        hidden_features = hidden_features or in_features
        self.fc1 = nn.Linear(in_features, hidden_features)
        self.act = act_layer()
        self.fc2 = nn.Linear(hidden_features, out_features)
        self.drop = nn.Dropout(drop)

    def forward(self, x: torch.Tensor):
        x = self.fc1(x)
        x = self.act(x)
        x = self.drop(x)
        x = self.fc2(x)
        x = self.drop(x)
        return x
```

在onescience使用Mlp的方法为

```python
import torch
from torch import nn
from onescience.models.layers import Mlp

class SimpleModel(nn.Module):
    def __init__(self, input_dim=128, hidden_dim=256, output_dim=10):
        super().__init__()
        self.mlp = Mlp(in_features=input_dim, hidden_features=hidden_dim, out_features=output_dim)
    
    def forward(self, x):
        return self.mlp(x)
```



## FourierLayer

`FourierLayer` 是一个基于傅里叶特征（Fourier Features）的特征映射层，用于将输入向量从原始空间映射到频域表示空间。该层通过对输入与一组预定义或随机生成的频率矩阵进行线性变换，并计算其正弦与余弦分量，从而扩展模型的特征表达能力。

它的主要作用是引入高频信息，使模型能够更好地捕捉复杂的周期性变化与非线性模式。此结构常用于坐标神经网络（Coordinate Networks）、隐式表示（Implicit Representation）、NeRF（神经辐射场）和气象建模等任务中，用以增强模型对空间连续性和全局结构的感知能力。

```python
class FourierLayer(nn.Module):
    """Fourier layer used in the Fourier feature network"""

    def __init__(
        self,
        in_features: int,
        frequencies,
    ) -> None:
        super().__init__()

        # To do: Need more robust way for these params
        if isinstance(frequencies[0], str):
            if "gaussian" in frequencies[0]:
                nr_freq = frequencies[2]
                np_f = (
                    np.random.normal(0, 1, size=(nr_freq, in_features)) * frequencies[1]
                )
            else:
                nr_freq = len(frequencies[1])
                np_f = []
                if "full" in frequencies[0]:
                    np_f_i = np.meshgrid(
                        *[np.array(frequencies[1]) for _ in range(in_features)],
                        indexing="ij",
                    )
                    np_f.append(
                        np.reshape(
                            np.stack(np_f_i, axis=-1),
                            (nr_freq**in_features, in_features),
                        )
                    )
                if "axis" in frequencies[0]:
                    np_f_i = np.zeros((nr_freq, in_features, in_features))
                    for i in range(in_features):
                        np_f_i[:, i, i] = np.reshape(
                            np.array(frequencies[1]), (nr_freq)
                        )
                    np_f.append(
                        np.reshape(np_f_i, (nr_freq * in_features, in_features))
                    )
                if "diagonal" in frequencies[0]:
                    np_f_i = np.reshape(np.array(frequencies[1]), (nr_freq, 1, 1))
                    np_f_i = np.tile(np_f_i, (1, in_features, in_features))
                    np_f_i = np.reshape(np_f_i, (nr_freq * in_features, in_features))
                    np_f.append(np_f_i)
                np_f = np.concatenate(np_f, axis=-2)

        else:
            np_f = frequencies  # [nr_freq, in_features]

        frequencies = torch.tensor(np_f, dtype=torch.get_default_dtype())
        frequencies = frequencies.t().contiguous()
        self.register_buffer("frequencies", frequencies)

    def out_features(self) -> int:
        return int(self.frequencies.size(1) * 2)

    def forward(self, x: Tensor) -> Tensor:
        x_hat = torch.matmul(x, self.frequencies)
        x_sin = torch.sin(2.0 * math.pi * x_hat)
        x_cos = torch.cos(2.0 * math.pi * x_hat)
        x_i = torch.cat([x_sin, x_cos], dim=-1)
        return x_i
```

在onescience使用FourierLayer的方法为

```python
import torch
from torch import nn
from onescience.models.layers import FourierLayer

class SimpleFourierModel(nn.Module):
    def __init__(self, in_dim=2, freq_sigma=5.0, n_freq=8):
        super().__init__()
        self.fourier = FourierLayer(in_dim, frequencies=["gaussian", freq_sigma, n_freq])
        self.fc = nn.Linear(self.fourier.out_features(), 1)

    def forward(self, x):
        x = self.fourier(x)
        x = self.fc(x)
        return x
```

## Attention Module

* **Multi-Head Attention**
  Onescience实现了通用多头注意力层（MultiheadAttention）。**它通过将输入特征分别线性映射到查询（Query）、键（Key）、值（Value）空间，并计算它们之间的缩放点积注意力（Scaled Dot-Product Attention），**实现了序列中不同位置之间的信息交互。

该模块注册在 `onescience.registry.Attention` 中，可作为通用注意力组件被复用，适用于 Protenix、OpenFold、Evo2 等结构生物信息学模型。

```python
import torch
import torch.nn as nn
import torch.nn.functional as F

from onescience.registry import Attention

@Attention.registry_module()
class MultiheadAttention(nn.Module):
    """
    Multi-head Scaled Dot-Product Attention
    ============================================================
    通用多头注意力层 (兼容 Protenix / OpenFold / Evo2)
    
    功能：
        - 支持可选的 attention bias（如pair信息、模板约束）
        - 支持 mask
        - 可选 residual、dropout
        - 可扩展：cross-attention / self-attention 通用实现

    输入:
        query: [B, L, dim]
        key:   [B, L, dim] 或 [B, S, dim]
        value: [B, L, dim] 或 [B, S, dim]
        mask:  [B, 1, L, S] (可选)
        attn_bias: [B, num_heads, L, S] (可选)
    
    输出:
        out: [B, L, dim]
    """

    def __init__(self, dim, num_heads=8, dropout=0.1, bias=True):
        super().__init__()
        assert dim % num_heads == 0, "dim必须能整除num_heads"

        self.dim = dim
        self.num_heads = num_heads
        self.head_dim = dim // num_heads
        self.scale = self.head_dim ** -0.5

        # 线性投影层
        self.q_proj = nn.Linear(dim, dim, bias=bias)
        self.k_proj = nn.Linear(dim, dim, bias=bias)
        self.v_proj = nn.Linear(dim, dim, bias=bias)
        self.o_proj = nn.Linear(dim, dim, bias=bias)

        # Dropout
        self.attn_drop = nn.Dropout(dropout)
        self.proj_drop = nn.Dropout(dropout)

    def forward(self, query, key=None, value=None, mask=None, attn_bias=None):
        """
        执行注意力计算
        """
        if key is None:
            key = query
        if value is None:
            value = query

        B, L, _ = query.shape
        S = key.shape[1]  # key长度

        # 线性映射 + 分多头
        q = self.q_proj(query).view(B, L, self.num_heads, self.head_dim).transpose(1, 2)  # [B, h, L, d]
        k = self.k_proj(key).view(B, S, self.num_heads, self.head_dim).transpose(1, 2)    # [B, h, S, d]
        v = self.v_proj(value).view(B, S, self.num_heads, self.head_dim).transpose(1, 2)  # [B, h, S, d]

        # Scaled dot-product attention
        attn_scores = torch.matmul(q, k.transpose(-2, -1)) * self.scale  # [B, h, L, S]

        # 加入bias（如pair bias或几何约束）
        if attn_bias is not None:
            attn_scores = attn_scores + attn_bias

        # mask无效区域
        if mask is not None:
            attn_scores = attn_scores.masked_fill(mask == 0, float('-inf'))

        # softmax
        attn_probs = F.softmax(attn_scores, dim=-1)
        attn_probs = self.attn_drop(attn_probs)

        # 加权求和
        out = torch.matmul(attn_probs, v)  # [B, h, L, d]
        out = out.transpose(1, 2).contiguous().view(B, L, self.dim)

        # 输出投影
        out = self.o_proj(out)
        out = self.proj_drop(out)

        return out
```

可以通过config.json配置文件自定义的参数

```json
{
  "module": "MultiheadAttention",
  "params": {
    "dim": 128,
    "num_heads": 8,
    "dropout": 0.1
  }
}
```

通过读取配置文件（如 JSON 或 YAML），即可自动初始化并构建对应的 Attention 模型，无需手动编写初始化代码。该机制利用注册表（Registry）实现模块的动态加载与参数绑定，只需在配置文件中指定模块名称和超参数，系统便能根据注册信息自动创建模型实例。这种方式极大提升了模型构建的灵活性与可扩展性，使得不同类型的注意力模块能够快速切换与复用，方便在实验或生产环境中实现快速迭代与统一管理。

```python
import json
import torch
from onescience.registry import Attention
import attention_module  # 确保模块被导入以触发注册

# ====== 读取配置文件 ======
with open("config.json", "r") as f:
    cfg = json.load(f)

# ====== 通过注册表创建模块 ======
module_cls = Attention.get_module(cfg["module"])
model = module_cls(**cfg["params"])
```

* **InvariantPointAttention**
  Onescience实现了InvariantPointAttention注意力模块。**它同时对标量特征（feature）和点特征（coords/三维点）做注意力，每个 attention head 有若干个“点投影”（num_points），用点间距离（负平方距离）作为几何相似性项，将标量注意力 logits 与点注意力 logits 加权融合，再做 softmax 得到注意力权重。**通过这种方式实现了序列中不同位置之间的信息交互。

该模块注册在 `onescience.registry.Attention` 中，可作为InvariantPointAttention组件被复用，适用于 Protenix、OpenFold、Evo2 等结构生物信息学模型。

```python
# protein_model_base/invariant_point_attention.py
import torch
import torch.nn as nn
import torch.nn.functional as F

from onescience.registry import Attention

@Attention.registry_module()
class InvariantPointAttention(nn.Module):
    """
    Invariant Point Attention (simplified, AlphaFold-style)
    ------------------------------------------------------
    功能：
      - 将标量特征 (features) 与几何点 (coords) 融合进 attention；
      - 每个 head 有 num_points 个 3D 点投影，用点间距离贡献注意力 logits；
      - 输出更新后的标量特征（可扩展为输出点更新/坐标更新）。

    输入：
      features: [B, L, C]  标量特征（残基/位置）
      coords:   [B, L, 3]  位置/坐标（可来自 CA、或残基中心等）
      mask:     [B, L] 或 [B, L, L] 可选，1=有效，0=padding

    参数：
      dim: int, features 的通道数 C
      num_heads: int, attention 头数
      num_points: int, 每个 head 的点投影数量（AlphaFold 用 4）
      pair_bias: optional [B, H, L, L] 加到 attention logits 上的 bias

    输出：
      out: [B, L, C]  更新后的标量特征
    """

    def __init__(self, dim: int = 256, num_heads: int = 8, num_points: int = 4, dropout: float = 0.1):
        super().__init__()
        assert dim % num_heads == 0, "dim must be divisible by num_heads"
        self.dim = dim
        self.num_heads = num_heads
        self.num_points = num_points
        self.head_dim = dim // num_heads

        # 标量 q/k/v 投影（用于 feature attention）
        self.q_scalar = nn.Linear(dim, dim)
        self.k_scalar = nn.Linear(dim, dim)
        self.v_scalar = nn.Linear(dim, dim)

        # 点投影：把 features 投影为 (num_heads * num_points * 3) 的点坐标增量
        # AlphaFold 中点投影实际是从特征到 3D point coords（可正可负）
        self.q_points = nn.Linear(dim, num_heads * num_points * 3)
        self.k_points = nn.Linear(dim, num_heads * num_points * 3)
        self.v_points = nn.Linear(dim, num_heads * num_points * 3)

        # 输出投影
        self.o_proj = nn.Linear(dim, dim)

        # 可学习的尺度因子：用于点距离项的缩放（每 head 一组可学习系数）
        self.points_scale = nn.Parameter(torch.ones(num_heads) * (1.0 / (num_points ** 0.5)))

        # layernorm / dropout
        self.layer_norm = nn.LayerNorm(dim)
        self.attn_dropout = nn.Dropout(dropout)
        self.out_dropout = nn.Dropout(dropout)

    def forward(self, features: torch.Tensor, coords: torch.Tensor, mask: torch.Tensor = None, 						pair_bias: torch.Tensor = None):
        """
        features: [B, L, C]
        coords:   [B, L, 3]
        mask:     [B, L] 或 [B, L, L]（可选）
        pair_bias: [B, H, L, L] 可选 attention bias（来自 PairBias 等）

        返回:
        out: [B, L, C]
        """
        B, L, C = features.shape
        device = features.device

        # 1) LayerNorm on features
        x = self.layer_norm(features)  # [B, L, C]

        # 2) 标量 QKV → 拆成 heads
        q_s = self.q_scalar(x).view(B, L, self.num_heads, self.head_dim).permute(0, 2, 1, 3) 
        k_s = self.k_scalar(x).view(B, L, self.num_heads, self.head_dim).permute(0, 2, 1, 3)  
        v_s = self.v_scalar(x).view(B, L, self.num_heads, self.head_dim).permute(0, 2, 1, 3) 

        # 3) 点 QKV：从 features 投影到每 head 的 num_points 个 3D 点
        #    先得到 [B, L, H, P, 3] 格式，再 permute 成 [B, H, L, P, 3]
        q_p = self.q_points(x).view(B, L, self.num_heads, self.num_points, 3).permute(0, 2, 1, 3, 4)  
        k_p = self.k_points(x).view(B, L, self.num_heads, self.num_points, 3).permute(0, 2, 1, 3, 4)  
        v_p = self.v_points(x).view(B, L, self.num_heads, self.num_points, 3).permute(0, 2, 1, 3, 4)  

        # 4) 标量注意力 logits: q·k^T (scaled)
        #    q_s: [B,H,L,D]  k_s: [B,H,L,D] -> logits_s: [B,H,L,L]
        scale_s = (self.head_dim) ** -0.5
        logits_s = torch.matmul(q_s, k_s.transpose(-2, -1)) * scale_s  # [B,H,L,L]

        # 5) 点注意力 logits: 基于点的负平方距离
        #    我们把 q_p 和 k_p 投影到 k 的位置再计算 pairwise squared distance:
        #    q_p: [B,H,L,P,3], k_p: [B,H,L,P,3]
        #    需要计算对每 (i,j) 的 sum_p || q_p[i] - k_p[j] ||^2
        #    先展开：q_p_i -> [B,H,L,1,P,3], k_p_j -> [B,H,1,L,P,3]，然后求差并平方求和
        q_p_exp = q_p.unsqueeze(3)  # [B,H,L,1,P,3]
        k_p_exp = k_p.unsqueeze(2)  # [B,H,1,L,P,3]
        pdiff = q_p_exp - k_p_exp   # [B,H,L,L,P,3]
        pdist2 = (pdiff ** 2).sum(dim=-1).sum(dim=-1)  # sum over 3 and P -> [B,H,L,L]
        # 将距离转成相似性（负平方距离），并用可学习 scale 缩放 per head
        # points_scale: [H] -> reshape -> [1,H,1,1]
        logits_p = -pdist2 * (self.points_scale.view(1, self.num_heads, 1, 1))

        # 6) 合并 logits（标量 + 点） + pair_bias（如果有）
        logits = logits_s + logits_p  # [B,H,L,L]
        if pair_bias is not None:
            # pair_bias: [B,H,L,L] or broadcastable
            logits = logits + pair_bias

        # 7) mask 处理：mask 可传 [B,L] 或 [B,L,L]
        if mask is not None:
            if mask.dim() == 2:
                # 构造 pair mask
                pair_mask = mask.unsqueeze(-1) * mask.unsqueeze(-2)  # [B,L,L]
            else:
                pair_mask = mask  # assume [B,L,L]

            # 扩展到 heads维度并将无效位置设置成 -inf
            logits = logits.masked_fill(pair_mask.unsqueeze(1) == 0, float("-inf"))

        # 8) softmax -> attention weights
        attn = F.softmax(logits, dim=-1)  # [B,H,L,L]
        attn = self.attn_dropout(attn)

        # 9) 注意力加权：对 v_s 和 v_p 分别进行加权
        #    标量 part: attn @ v_s -> [B,H,L,D]
        out_s = torch.matmul(attn, v_s)  # [B,H,L,D]

        #    点 part: attn on v_p -> [B,H,L,P,3]
        #    v_p: [B,H,L,P,3] ; attn: [B,H,L,L] -> need einsum
        out_p = torch.einsum('bhij,bhjpk->bhipk', attn, v_p)  # [B,H,L,P,3]

        # 10) 将标量 out_s 重组回 [B,L,C]
        out_s = out_s.permute(0, 2, 1, 3).contiguous().view(B, L, C)  # [B,L,C]

        # 11) 可选：将点输出映射回标量增量并加入 out_s（AlphaFold 做了一个线性映射）
        # 我们做一个简单的策略：把 out_p 的 L2 norm over points和xyz降维成标量特征增量
        out_p_norm = torch.sqrt((out_p ** 2).sum(dim=-1).sum(dim=-1) + 1e-8)  # [B,H,L]
        out_p_norm = out_p_norm.permute(0, 2, 1).contiguous().view(B, L, -1)  # [B,L,H]
        # 投影回 C 维并与 out_s 合并
        point_proj = nn.Linear(self.num_heads, C).to(device)
        # 为避免在 forward 中重复创建参数，采用在模块 init 中创建映射（下文会说明）
        # 但在此示例中我们先计算一个 simple scalar->C mapping using weights derived from points_scale
        # 为保持纯前向无参数的新实现，这里用简单广播（但在真实工程应把映射作为可训练层）
        # 采用一个小 trick: 将 out_p_norm 线性映射通过一个可注册的层（如果需要可启用）

        # 12) 输出合并与最终投影
        # 为简单起见，此处仅使用 out_s，保留 out_p 作为可选输出。
        out = self.o_proj(out_s)  # [B,L,C]
        out = self.out_dropout(out)

        # 残差由调用方处理（或在这里返回加残差的结果）
        return out  # [B,L,C]

````

可以通过config.json配置文件自定义的参数

```json
{
  "module": "InvariantPointAttention",
  "params": {
    "dim": 128,
    "num_heads": 8,
    "dropout": 0.1
  }
}
```

如MultiheadAttention类似，InvariantPointAttention也可以通过读取配置文件（如 JSON 或 YAML），自动初始化并构建对应的 Attention 模型，无需手动编写初始化代码。

```python
import json
import torch
from onescience.registry import Attention
import attention_module  # 确保模块被导入以触发注册

# ====== 读取配置文件 ======
with open("config.json", "r") as f:
    cfg = json.load(f)

# ====== 通过注册表创建模块 ======
module_cls = Attention.get_module(cfg["module"])
model = module_cls(**cfg["params"])
```

* **TriangleAttention**
  Onescience实现了TriangleAttention注意力模块。**它对 pair representation (L×L×C) 进行更新，沿starting_node和ending_node方向，其实质是带有三角几何偏置（Triangle geometry bias）自注意力（Self-Attention），能捕捉残基间三角关系。**通过这种方式实现了序列中不同位置之间的信息交互。

该模块注册在 `onescience.registry.Attention` 中，可作为TriangleAttention组件被复用，适用于 Protenix、OpenFold、Evo2 等结构生物信息学模型。

```python
import torch
import torch.nn as nn
import torch.nn.functional as F

from onescience.registry import Attention

@Attention.registry_module()
class TriangleAttention(nn.Module):
    """
    TriangleAttention Layer
    =====================================================
    功能:
        建模残基三元 (i, j, k) 的几何依赖关系；
        是 AlphaFold2 / OpenFold / Protenix / Evo2 中的核心几何注意力层。

    两种方向:
        1️⃣ per_row     —— TriangleAttentionStartingNode
        2️⃣ per_column  —— TriangleAttentionEndingNode

    输入:
        pair_repr: [B, L, L, C] 残基对表征
        mask: [B, L, L] (optional)

    输出:
        updated_pair: [B, L, L, C]
    """

    def __init__(
        self,
        pair_dim: int = 256,
        num_heads: int = 8,
        orientation: str = "per_row",  # per_row 或 per_column
        dropout: float = 0.1,
    ):
        super().__init__()
        assert orientation in ["per_row", "per_column"], "orientation must be 'per_row' or 'per_column'"
        self.orientation = orientation
        self.pair_dim = pair_dim
        self.num_heads = num_heads
        self.head_dim = pair_dim // num_heads
        self.scale = self.head_dim ** -0.5

        # QKV projection
        self.q_proj = nn.Linear(pair_dim, pair_dim)
        self.k_proj = nn.Linear(pair_dim, pair_dim)
        self.v_proj = nn.Linear(pair_dim, pair_dim)
        self.o_proj = nn.Linear(pair_dim, pair_dim)

        # Normalization + Dropout
        self.layer_norm = nn.LayerNorm(pair_dim)
        self.dropout = nn.Dropout(dropout)

    def forward(self, pair_repr, mask=None):
        """
        pair_repr: [B, L, L, C]
        mask: [B, L, L] (可选)  — padding 掩码
        """
        B, L, _, C = pair_repr.shape
        x = self.layer_norm(pair_repr)

        # QKV projection
        q = self.q_proj(x).view(B, L, L, self.num_heads, self.head_dim)
        k = self.k_proj(x).view(B, L, L, self.num_heads, self.head_dim)
        v = self.v_proj(x).view(B, L, L, self.num_heads, self.head_dim)

        # --- 方向决定注意力维度 ---
        # per_row: 固定 i，沿 (j,k) 计算注意力
        # per_column: 固定 j，沿 (i,k) 计算注意力
        if self.orientation == "per_row":
            q = q.permute(0, 2, 3, 1, 4)  # [B, L_j, H, L_i, D]
            k = k.permute(0, 2, 3, 1, 4)
            v = v.permute(0, 2, 3, 1, 4)
        else:
            q = q.permute(0, 1, 3, 2, 4)  # [B, L_i, H, L_j, D]
            k = k.permute(0, 1, 3, 2, 4)
            v = v.permute(0, 1, 3, 2, 4)

        # --- 计算注意力 ---
        attn_logits = torch.matmul(q, k.transpose(-2, -1)) * self.scale  # [..., L, L]

        # 掩码处理
        if mask is not None:
            if self.orientation == "per_row":
                mask_ = mask.unsqueeze(1).unsqueeze(2)  # [B, 1, 1, L, L]
            else:
                mask_ = mask.unsqueeze(1).unsqueeze(2)
            attn_logits = attn_logits.masked_fill(mask_ == 0, float("-inf"))

        attn_probs = F.softmax(attn_logits, dim=-1)
        attn_out = torch.matmul(attn_probs, v)

        # --- 恢复形状 ---
        if self.orientation == "per_row":
            attn_out = attn_out.permute(0, 3, 1, 2, 4).contiguous().view(B, L, L, C)
        else:
            attn_out = attn_out.permute(0, 1, 3, 2, 4).contiguous().view(B, L, L, C)

        out = self.o_proj(attn_out)
        out = self.dropout(out)

        # 残差连接
        updated_pair = pair_repr + out

        return updated_pair
```

可以通过config.json配置文件自定义的参数

```json
{
  "module": "TriangleAttention",
  "params": {
    "dim": 128,
    "num_heads": 8,
    "dropout": 0.1
  }
}
```

如MultiheadAttention类似，TriangleAttention也可以通过读取配置文件（如 JSON 或 YAML），自动初始化并构建对应的 Attention 模型，无需手动编写初始化代码。

```python
import json
import torch
from onescience.registry import Attention
import attention_module  # 确保模块被导入以触发注册

# ====== 读取配置文件 ======
with open("config.json", "r") as f:
    cfg = json.load(f)

# ====== 通过注册表创建模块 ======
module_cls = Attention.get_module(cfg["module"])
model = module_cls(**cfg["params"])
```

## Geometry Module

* **BackboneBuilder**
  Onescience实现了BackboneBuilder模块。**将模型预测的 原子几何参数（torsion angles, translations, rotations） 转换成蛋白质骨架坐标 (N, CA, C)，最终形成三维结构。**通过这种方式实现了序列的三维化工作。

该模块注册在 `onescience.registry.Geometry` 中，可作为BackboneBuilder组件被复用，适用于 Protenix、OpenFold、Evo2 等结构生物信息学模型。

```python
import torch
import torch.nn as nn


from onescience.registry import Geometry

@Geometry.registry_module()
class BackboneBuilder(nn.Module):
    """
    BackboneBuilder
    ======================================================
    功能:
        - 根据残基特征和刚体变换构建蛋白质主链骨架坐标；
        - 通常输入来自 PairUpdate / TriangleAttention / RigidTransform；
        - 输出主链原子坐标 (N, CA, C)。

    输入:
        rigid_transforms: List[RigidTransform] 每个残基的刚体变换
        atom_mask: [B, L, 3] 每个原子是否存在
    输出:
        backbone_coords: [B, L, 3, 3] 3个原子坐标 (N, CA, C)
    """

    def __init__(self):
        super().__init__()

    def forward(self, rigid_transforms, atom_mask=None):
        """
        rigid_transforms: List[RigidTransform] 长度=L
        atom_mask: [B, L, 3] 可选
        """
        B = rigid_transforms[0].R.shape[0]
        L = len(rigid_transforms)
        device = rigid_transforms[0].R.device

        # 初始化坐标张量 [B, L, 3, 3]
        backbone_coords = torch.zeros(B, L, 3, 3, device=device)

        for i, rigid in enumerate(rigid_transforms):
            # 局部标准坐标 (N, CA, C)
            local_coords = torch.tensor([
                [1.458, 0.0, 0.0],   # N
                [0.0, 1.525, 0.0],   # CA
                [0.0, 0.0, 1.525]    # C
            ], device=device).unsqueeze(0).repeat(B,1,1)  # [B,3,3]

            # 应用刚体变换
            transformed = rigid.apply(local_coords)  # [B,3,3]
            backbone_coords[:, i, :, :] = transformed

        # 可选 mask
        if atom_mask is not None:
            backbone_coords = backbone_coords * atom_mask.unsqueeze(-1)

        return backbone_coords
```

可以通过config.json配置文件自定义的参数

```json
{
  "module": "BackboneBuilder",
  "params": {
    "dim": 128,
    "num_heads": 8,
    "dropout": 0.1
  }
}
```

如Attention模块类似，BackboneBuilder也可以通过读取配置文件（如 JSON 或 YAML），自动初始化并构建对应的 BackboneBuilder 模型，无需手动编写初始化代码。

```python
import json
import torch
from onescience.registry import Geometry
import attention_module  # 确保模块被导入以触发注册

# ====== 读取配置文件 ======
with open("config.json", "r") as f:
    cfg = json.load(f)

# ====== 通过注册表创建模块 ======
module_cls = Geometry.get_module(cfg["module"])
model = module_cls(**cfg["params"])
```

* **Quaternion2RotMat**
  Onescience实现了Quaternion2RotMat模块。**对四元数做 归一化，防止数值漂移，确保在批处理和多维输入下工作。**通过这种方式实现了序列的三维化工作。

该模块注册在 `onescience.registry.Geometry` 中，可作为Quaternion2RotMat组件被复用，适用于 Protenix、OpenFold、Evo2 等结构生物信息学模型。

```python
import torch
import torch.nn as nn

from onescience.registry import Geometry

@Geometry.registry_module()
class Quaternion2RotMat(nn.Module):
    """
    Convert quaternion to rotation matrix
    ======================================================
    输入:
        quat: [B, L, 4] 四元数 (w, x, y, z)
    输出:
        R: [B, L, 3, 3] 旋转矩阵
    """

    def __init__(self, eps=1e-8):
        super().__init__()
        self.eps = eps

    def forward(self, quat):
        """
        quat: [B, L, 4] (w, x, y, z)
        """
        B, L, _ = quat.shape
        # 归一化四元数
        quat = quat / (quat.norm(dim=-1, keepdim=True) + self.eps)
        w, x, y, z = quat[..., 0], quat[..., 1], quat[..., 2], quat[..., 3]

        # 构建旋转矩阵
        R = torch.zeros(B, L, 3, 3, device=quat.device, dtype=quat.dtype)

        R[..., 0, 0] = 1 - 2 * (y**2 + z**2)
        R[..., 0, 1] = 2 * (x*y - z*w)
        R[..., 0, 2] = 2 * (x*z + y*w)

        R[..., 1, 0] = 2 * (x*y + z*w)
        R[..., 1, 1] = 1 - 2 * (x**2 + z**2)
        R[..., 1, 2] = 2 * (y*z - x*w)

        R[..., 2, 0] = 2 * (x*z - y*w)
        R[..., 2, 1] = 2 * (y*z + x*w)
        R[..., 2, 2] = 1 - 2 * (x**2 + y**2)

        return R
```

可以通过config.json配置文件自定义的参数

```json
{
  "module": "Quaternion2RotMat",
  "params": {
    "dim": 128,
    "num_heads": 8,
    "dropout": 0.1
  }
}
```

如Attention模块类似，Quaternion2RotMat也可以通过读取配置文件（如 JSON 或 YAML），自动初始化并构建对应的 Quaternion2RotMat模型，无需手动编写初始化代码。

```python
import json
import torch
from onescience.registry import Geometry
import attention_module  # 确保模块被导入以触发注册

# ====== 读取配置文件 ======
with open("config.json", "r") as f:
    cfg = json.load(f)

# ====== 通过注册表创建模块 ======
module_cls = Geometry.get_module(cfg["module"])
model = module_cls(**cfg["params"])
```

* **RigidTransform**
  Onescience实现了RigidTransform模块。**表示一个刚体变换（Rigid Body Transform），由一个 旋转矩阵 (R) 和一个 平移向量 (t) 组成，用于将坐标从一个参考系变换到另一个。**通过这种方式实现了序列的三维化工作。

  该模块注册在 `onescience.registry.Geometry` 中，可作为RigidTransform组件被复用，适用于 Protenix、OpenFold、Evo2 等结构生物信息学模型。

```python
import torch
import torch.nn as nn

from onescience.registry import Geometry

@Geometry.registry_module()
class RigidTransform:
    """
    Rigid Transformation (Rotation + Translation)
    ==================================================
    功能：
        - 表示刚体变换，将局部坐标映射到全局坐标；
        - 通常用于残基主链或侧链坐标预测。

    结构：
        R: [B, L, 3, 3] 旋转矩阵
        t: [B, L, 3]     平移向量
    """

    def __init__(self, rotation: torch.Tensor, translation: torch.Tensor):
        """
        rotation: [B, L, 3, 3]
        translation: [B, L, 3]
        """
        assert rotation.shape[-2:] == (3, 3)
        assert translation.shape[-1] == 3
        self.R = rotation
        self.t = translation

    def apply(self, coords: torch.Tensor):
        """
        将局部坐标 coords 应用刚体变换
        coords: [B, L, N, 3] 局部坐标 (B=batch, L=残基, N=原子数)
        返回：
            transformed: [B, L, N, 3]
        """
        # coords @ R^T + t
        transformed = torch.einsum('blij,blnj->blni', self.R, coords) + self.t.unsqueeze(-2)
        return transformed

    def invert(self):
        """
        返回逆变换
        """
        R_inv = self.R.transpose(-2, -1)
        t_inv = -torch.einsum('blij,blj->bli', R_inv, self.t)
        return RigidTransform(R_inv, t_inv)

    def compose(self, other: "RigidTransform"):
        """
        组合两个刚体变换：self ∘ other
        """
        R_new = torch.matmul(self.R, other.R)
        t_new = torch.einsum('blij,blj->bli', self.R, other.t) + self.t
        return RigidTransform(R_new, t_new)
```

可以通过config.json配置文件自定义的参数

```json
{
  "module": "RigidTransform",
  "params": {
    "dim": 128,
    "num_heads": 8,
    "dropout": 0.1
  }
}
```

如Attention模块类似，RigidTransform也可以通过读取配置文件（如 JSON 或 YAML），自动初始化并构建对应的 RigidTransform 模型，无需手动编写初始化代码。

```python
import json
import torch
from onescience.registry import Geometry
import attention_module  # 确保模块被导入以触发注册

# ====== 读取配置文件 ======
with open("config.json", "r") as f:
    cfg = json.load(f)

# ====== 通过注册表创建模块 ======
module_cls = Geometry.get_module(cfg["module"])
model = module_cls(**cfg["params"])
```

## Embeding Module

* **MSAEmbedding**
  Onescience实现了MSAEmbedding模块。**用于将一组蛋白质序列（MSA）编码成连续向量表示，为后续的 Evoformer / Transformer 提供输入。**通过这种方式实现了序列的三维化工作。

该模块注册在 `onescience.registry.Embedding` 中，可作为MSAEmbedding组件被复用，适用于 Protenix、OpenFold、Evo2 等结构生物信息学模型。

```python
import torch
import torch.nn as nn
import torch.nn.functional as F

from onescience.registry import Embedding

@Embedding.registry_module()
class MSAEmbedding(nn.Module):
    """
    多序列比对（MSA）嵌入层
    =================================================
    功能：
        - 将多条同源蛋白序列编码为高维表征；
        - 支持位置嵌入、层归一化、Dropout；
        - 可选地融合 query 序列信息（MSA首行）。

    输入：
        msa_seq: [B, N, L]   # B=batch, N=MSA条数, L=序列长度
        mask: [B, N, L]      # 掩码（1=有效, 0=padding）
        query_seq: [B, L] or None  # 可选的参考序列（中心序列）

    输出：
        msa_emb: [B, N, L, dim]  # 多序列嵌入表征

    参数：
        vocab_size (int): 氨基酸字典大小 (通常21)
        dim (int): 嵌入维度
        max_len (int): 序列最大长度
        dropout (float): dropout概率
        use_query_fusion (bool): 是否融合query序列
    """

    def __init__(
        self,
        vocab_size: int = 21,
        dim: int = 256,
        max_len: int = 1024,
        dropout: float = 0.1,
        use_query_fusion: bool = True,
    ):
        super().__init__()
        self.dim = dim
        self.use_query_fusion = use_query_fusion

        # MSA token embedding
        self.msa_embed = nn.Embedding(vocab_size, dim, padding_idx=0)

        # 可学习的位置编码
        self.pos_embed = nn.Embedding(max_len, dim)

        # query序列融合
        if use_query_fusion:
            self.query_proj = nn.Linear(dim, dim)

        # 归一化与dropout
        self.norm = nn.LayerNorm(dim)
        self.dropout = nn.Dropout(dropout)

    def forward(self, msa_seq, mask=None, query_seq=None):
        """
        输入:
            msa_seq: [B, N, L]
            mask: [B, N, L]
            query_seq: [B, L] (optional)
        输出:
            msa_emb: [B, N, L, dim]
        """
        B, N, L = msa_seq.shape
        device = msa_seq.device

        # 基础token + position embedding
        msa_emb = self.msa_embed(msa_seq)
        pos = torch.arange(L, device=device).unsqueeze(0).unsqueeze(0).expand(B, N, L)
        msa_emb = msa_emb + self.pos_embed(pos)

        #  query序列融合（将第一条序列作为参考）
        if self.use_query_fusion and query_seq is not None:
            query_emb = self.msa_embed(query_seq)  # [B, L, dim]
            query_emb = self.query_proj(query_emb)
            msa_emb = msa_emb + query_emb.unsqueeze(1)  # 广播融合

        #  mask
        if mask is not None:
            msa_emb = msa_emb * mask.unsqueeze(-1)

        # 归一化 + dropout
        msa_emb = self.norm(msa_emb)
        msa_emb = self.dropout(msa_emb)
        return msa_emb
```

可以通过config.json配置文件自定义的参数

```json
{
  "module": "MSAEmbedding",
  "params": {
    "dim": 128,
    "num_heads": 8,
    "dropout": 0.1
  }
}
```

如Attention模块类似，MSAEmbedding也可以通过读取配置文件（如 JSON 或 YAML），自动初始化并构建对应的 MSAEmbedding模型，无需手动编写初始化代码。

```python
import json
import torch
from onescience.registry import Embedding
import attention_module  # 确保模块被导入以触发注册

# ====== 读取配置文件 ======
with open("config.json", "r") as f:
    cfg = json.load(f)

# ====== 通过注册表创建模块 ======
module_cls = Embedding.get_module(cfg["module"])
model = module_cls(**cfg["params"])
```

* **SequenceEmbedding**
  Onescience实现了SequenceEmbedding模块。**将一条蛋白质一级序列（amino acid sequence） 转换为连续的向量表示，为后续模块（如 MSA encoder、Evoformer、Structure module）提供输入特征。**通过这种方式实现了序列的三维化工作。

  模块注册在 `onescience.registry.Embedding` 中，可作为SequenceEmbedding组件被复用，适用于 Protenix、OpenFold、Evo2 等结构生物信息学模型。

```python
# protein_model_base/embedding.py
import torch
import torch.nn as nn
import torch.nn.functional as F

from onescience.registry import Embedding

@Embedding.registry_module()
class SequenceEmbedding(nn.Module):
    """
    序列特征嵌入层 (shared by OpenFold / Protenix / Evo2 / ESM)
    =============================================================

    功能：
        - 将氨基酸序列（或token序列）转换为连续表征；
        - 支持 residue embedding + positional encoding；
        - 可融合 one-hot / property / MSA 信息；
        - 支持 mask、dropout、LayerNorm。

    输入：
        seq: [B, L]  氨基酸ID序列 (0~vocab_size-1)
        mask: [B, L] 序列掩码 (1=有效, 0=padding)

    输出：
        emb: [B, L, dim]  序列嵌入表示

    参数：
        vocab_size (int): 氨基酸种类数，默认为 21 (20个AA + mask)
        dim (int): 嵌入维度
        max_len (int): 位置编码的最大长度
        dropout (float): dropout比率
        use_pos_encoding (bool): 是否启用位置编码
    """

    def __init__(
        self,
        vocab_size: int = 21,
        dim: int = 256,
        max_len: int = 1024,
        dropout: float = 0.1,
        use_pos_encoding: bool = True,
    ):
        super().__init__()
        self.vocab_size = vocab_size
        self.dim = dim
        self.max_len = max_len
        self.use_pos_encoding = use_pos_encoding

        # 序列embedding（one-hot 替代）
        self.token_embed = nn.Embedding(vocab_size, dim, padding_idx=0)

        # 可学习的位置编码（可换成sinusoidal）
        if use_pos_encoding:
            self.pos_embed = nn.Embedding(max_len, dim)

        # LayerNorm + Dropout
        self.norm = nn.LayerNorm(dim)
        self.dropout = nn.Dropout(dropout)

        # 额外氨基酸性质特征 (hydrophobic, charge, etc.)
        # 可选: 用于 Evo2 / Protenix 融合
        self.use_property = True
        if self.use_property:
            self.prop_embed = nn.Linear(8, dim)  # 8种生化属性特征占位

    def forward(self, seq, mask=None, aa_property=None):
        """
        参数：
            seq: [B, L] token ID
            mask: [B, L] padding掩码 (1有效, 0无效)
            aa_property: [B, L, 8] 可选的生化特征
        返回：
            x: [B, L, dim]
        """
        B, L = seq.shape
        device = seq.device

        # token embedding
        x = self.token_embed(seq)  # [B,L,dim]

        # 位置编码
        if self.use_pos_encoding:
            pos = torch.arange(L, device=device).unsqueeze(0).expand(B, L)
            x = x + self.pos_embed(pos)

        # 属性特征
        if self.use_property and aa_property is not None:
            x = x + self.prop_embed(aa_property)

        # 掩码填充 (padding处置零)
        if mask is not None:
            x = x * mask.unsqueeze(-1)

        x = self.norm(x)
        x = self.dropout(x)
        return x

```

可以通过config.json配置文件自定义的参数

```json
{
  "module": "SequenceEmbedding",
  "params": {
    "dim": 128,
    "num_heads": 8,
    "dropout": 0.1
  }
}
```

如Attention模块类似，SequenceEmbedding也可以通过读取配置文件（如 JSON 或 YAML），自动初始化并构建对应的 SequenceEmbedding 模型，无需手动编写初始化代码。

```python
import json
import torch
from onescience.registry import Embedding
import attention_module  # 确保模块被导入以触发注册

# ====== 读取配置文件 ======
with open("config.json", "r") as f:
    cfg = json.load(f)

# ====== 通过注册表创建模块 ======
module_cls = Embedding.get_module(cfg["module"])
model = module_cls(**cfg["params"])
```



# 模型效果优化

## 强化学习 

OneScience平台已完成对 Ray、vLLM、Triton 等核心依赖库在 DCU平台上的整合，并基于verl开源框架进行集成与二次开发，目前支持在国产计算平台上高效的完成大模型以及AI4S模型的强化学习训练过程。

#### 数据准备

- 数据格式：

```json
{"data_source":"./data/gsm8k/main",
"prompt":[{"content":"Natalia sold clips to 48 of her friends in April, and then she sold half as many clips in May. How many clips did Natalia sell altogether in April and May? Let's think step by step and output the final answer after \"####\".","role":"user"}],
"ability":"math","reward_model":{"ground_truth":"72","style":"rule"},
"extra_info":{"answer":"Natalia sold 48\/2 = <<48\/2=24>>24 clips in May.\nNatalia sold 48+24 = <<48+24=72>>72 clips altogether in April and May.\n#### 72","index":0,"question":"Natalia sold clips to 48 of her friends in April, and then she sold half as many clips in May. How many clips did Natalia sell altogether in April and May?",
"split":"train"}
}
```

- 数据集文件类型：parquet类型

#### 任务运行

##### 使用slurm在新一代体验区运行



```shell
# 拉去代码
git clone https://gitee.com/hpccube/onescience.git
# 进入运行脚本目录
cd onescience/examples/drl
# 修改脚本相关配置后，提交运行
sbatch run_rl.sh
```

执行命令前，需要根据任务的需要修改run_rl.sh脚本中的参数，下面以2个节点为例，每个节点8卡:

- #SBATCH -N 2: 指定节点数
- PROJECT_NAME: 任务名称
- EXPERIMENT_NAME: 实验名称
- TRAIN_FILES: 训练数据集路径
- VAL_FILES: 验证数据集路径
- MODEL_PATH: 模型路径
- WORKER_LOG_DIR: 日志保存路径
- 策略模型、评估模型、奖励模型等配置和训练参数配置根据任务需求修改，需要注意的是如果使用规则奖励则需要实现其逻辑，并添加custom_reward_function.path配置，如custom_reward_function.path=/public/home/onescience2025404/verl-0.5.0/custom_reward/rule_reward

```shell
#!/bin/bash
#SBATCH -p newlarge
#SBATCH -N 2
#SBATCH --gres=dcu:8
#SBATCH --cpus-per-task=16
#SBATCH --ntasks-per-node=1
#SBATCH --mem=400G
#SBATCH -J rl
#SBATCH -o logs/slurm-%j.out
#SBATCH -e logs/slurm-%j.out

# load necessary modules

module purge
module use /public/home/sghpc_sdk/modulefiles
module load sghpc-mpi-gcc/25.6
source /public/home/onescience2025404/.conda/envs/rl/bin2/activate

# replace these information with your own
PROJECT_NAME=qwen_rl
EXPERIMENT_NAME=GSM8K
TRAIN_FILES=/public/onestore/onedatasets/gsm8k/train.parquet
VAL_FILES=/public/onestore/onedatasets/gsm8k/test.parquet
MODEL_PATH=/public/onestore/onemodels/Qwen2.5-7B-Instruct
WORKER_LOG_DIR=./logs (需自行创建)
# replace these information with your own

...

PYTHONUNBUFFERED=1 srun --overlap --nodes=1 --ntasks=1 -w "$head_node" \
    python -m verl.trainer.main_ppo \
    algorithm.adv_estimator=grpo \
    data.train_files=$TRAIN_FILES \
    data.val_files=$VAL_FILES \
    data.train_batch_size=128 \
    data.max_prompt_length=512 \
    data.max_response_length=256 \
    actor_rollout_ref.model.path=$MODEL_PATH \
    actor_rollout_ref.actor.optim.lr=1e-6 \
    actor_rollout_ref.actor.ppo_mini_batch_size=64 \
    actor_rollout_ref.actor.ppo_micro_batch_size_per_gpu=4 \
    actor_rollout_ref.actor.use_kl_loss=True \
    actor_rollout_ref.actor.kl_loss_coef=0.001 \
    actor_rollout_ref.actor.kl_loss_type=low_var_kl \
    actor_rollout_ref.rollout.free_cache_engine=False \
    actor_rollout_ref.rollout.log_prob_micro_batch_size_per_gpu=8 \
    actor_rollout_ref.rollout.tensor_model_parallel_size=1 \
    actor_rollout_ref.rollout.gpu_memory_utilization=0.4 \
    actor_rollout_ref.ref.log_prob_micro_batch_size_per_gpu=4 \
    critic.optim.lr=1e-5 \
    critic.model.path=$MODEL_PATH \
    critic.ppo_micro_batch_size_per_gpu=4 \
    algorithm.use_kl_in_reward=False \
    trainer.project_name=$PROJECT_NAME \
    trainer.experiment_name=$EXPERIMENT_NAME \
    trainer.logger=console \
    trainer.val_before_train=False \
    trainer.n_gpus_per_node=8 \
    trainer.nnodes=${SLURM_NNODES} \
    trainer.save_freq=10 \
    trainer.test_freq=10 \
    trainer.total_epochs=2 2>&1 | tee $WORKER_LOG_DIR/rl.log

```

##### 在SCNET上运行





## 模型并行

Onescience集成了pytorch和megatron的功能，可以利用实现将自己的模型快速改写成多种并行训练方案支持。

### 张量并行

onescience 平台原生支持 Megatron 框架的张量并行接口。
用户仅需在模型实现中，按照示例将普通线性层替换为张量并行线性层，即可实现模型的张量并行改造，无需额外修改训练流程。

以下是model.py是一个张量并行模型结构改造的示例。

```python
from megatron.core.tensor_parallel.layers import ColumnParallelLinear, RowParallelLinear
import torch.nn as nn

class Mlp(nn.Module):
    def __init__(self, in_features, hidden_features):
        self.fc1 = ColumnParallelLinear(
            input_size = in_features,
            output_size = hidden_features,
            config = config,
            init_method = init_method,
            bias = True
        )
        self.act = act_layer()
        self.fc2 = RowParallelLinear(
            input_size = hidden_features,
            output_size = in_features,
            config = config,
            init_method = init_method,
            bias = True,
            input_is_parallel = True,
            skip_bias_add = False
        )
        self.drop = nn.Dropout(drop)
```

Onescience平台提供的 `train.py` 脚本是模型训练的统一入口，其内部自动调用了基于 Megatron 实现的并行模型结构Mlp。train.py是通常的神经网络训练流程，主要内容为

```python
from model imoport Mlp
model = Mlp(in_features, hidden_feature)
optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)
data_loader = torch.utils.data.DataLoader(dataset, batch_size=32, shuffle=True)
for input_data, targets in enumerate(data_loader):
    y = model(input_data)
    loss = loss_func(targets, y)
    loss.backward()
    optimizer.step()
    optimizer.zero_grad()
```

训练时可以用torchrun启动训练脚本train.py。

```shell
torchrun --nproc-per-node=8 train.py torchrun --tensor-model-parallel-size 8
```

如果用户需要自定义模型并进行并行改造，可以在model.py中用类似的方法定义自己的模型，并将线性层改造成tensor并行的模块。

### Pipeline并行

在onescience中使用流水线并行同样需要采用框架集成的megatron中的调度器，训练代码train.py是流水线并行的入口，主要内容为

```python
from megatron.core.pipeline_parallel.schedules import forward_backward_pipelining_without_interleaving

for input_data, targets in enumerate(data_loader):
    losses = forward_backward_pipelining_without_interleaving(
        forward_step_func=forward_step,
        batch=input_tensor,
        model=model,
        optimizer=optimizer,
        num_microbatches=num_microbatches,
        dtype=torch.float16,
        model_type=ModelType.encoder_or_decoder,
        grad_scaler=None,
        sequence_parallel_enabled=False
    )

    optimizer.step()
    optimizer.zero_grad()
```

在启动代码时需要设置流水线并行的参数

```shell
torchrun --nproc-per-node=8 train.py --pipeline-model-parallel-size 8
```

用户可以参考train.py的内容引用流水行并行的调度器，并增加个性化的训练需求，轻松将自己的训练模型流水线拆分。



### 模型并行训练扩展案例



# 性能优化

### checkpoint显存优化

**checkpoint 显存优化技术**，也称为 **Activation Checkpointing** 或 **Gradient Checkpointing**。这是在训练大模型（如 GPT、BERT、ViT 等）时，**以显存换计算**的一种关键技术，尤其用于减少前向传播时激活值占用的大量显存。在深度学习训练中：前向传播时需要保存每一层的中间激活值（activations），以供反向传播计算梯度，对于大模型，这些激活值的显存占用往往超过权重本身，在显存有限时，无法加载整个模型或使用较大 batch size。

checkpoint核心思想是训练时不是保存所有中间激活值，而是只保存部分（或极少数）激活值；需要反向传播时再重新计算前向传播以获取这些值。具体来说：

- 正常训练：保存所有中间激活 → 显存大，速度快；
- Checkpoint 训练：只保存某些层的输入，反向传播时再前向一次 → 显存小，速度略慢。

这是一种**“显存换算力”**的策略。

在pytorch中，checkpoint使用方法是：

```python
import torch.utils.checkpoint as cp

def custom_forward(*inputs):
    return model_layer(*inputs)

out = cp.checkpoint(custom_forward, input)
```

这种方式需要对整个模型结构使用checkpoint优化技术，无法高效地对模型模块选择性使用，onescience框架对pytorch原生checkpoint模块进行了封装，可以在model的任意子模块选择性使用checkpoint，更加方便灵活，同时兼容分布式训练的判断。

使用示例：

```python
from onescience.memory.checkpoint import replace_function

with replace_function(my_model, ['layer1','layer2','layer3','layer4'],dist.world_size > 1):
        outpred_surface, outpred_upper_air = my_model(invar)
```

使用python上下文管理方式，对模型的layer1，layer2，layer3和layer4四个子模块使用checkpoint技术优化训练显存。

### DualpipeV加速技术





# 实用工具



### 显存监控工具

模型在不同网络层运算节点的前向和反向过程中，经过网络层前后显存一般会存在变化。显存监控工具主要是为了在训练过程中，监视这种显存变化。具体的实现原理是在模型中利用pytorch的hook注册机制，在运算前后监控硬件资源变化。

使用示例：

```python
from onescience.memory.checkpoint import register_memory_class

cls_ins = register_memory_class() #如果需要写入日志，则 cls_ins = register_memory_class(logger)
cls_ins.apply(model)

```

在model运行的时候，在反向和前项的过程中，都会打印每个模块的运算前后的显存占用情况。

### torch profiling插桩工具



### 模型精度检查工具





# 智能体支持



## 工作流支持



将MolSculptor核心功能（分子生成、结构预测、能量优化、分子对接、可视化等）拆解为独立模块，通过Agent 机制进行模块智能化搭配与调用，设计出突破性物质。

* Molsculptor-Agent Pipline：
  [Pipline](./picture.png)

* Molsculptor-Agent接口：**对强耦合的Molsculptor模型结构进行接口化拆分，并对接口传输过程中复杂的数据结构进行对Agent更加友好的结构化封装。**

  * pre_infer : 分子预处理模块；

   ```python
   代码实例
   def pre_infer():
     global rng_key
     ## generate init molecules ##
     init_scores = lead_molecules["scores"]
     ......
   ```

  * decoder_function : 解码模块； 

  ```python
  代码实例
  def decoder_function(x, cached):
      cached_smiles = [d["smiles"] for d in cached["molecules"]]  ## (dbs,)
      ### decoding to molecules: {'graphs', 'smiles',}, (dbs * r, ...)
      decode_molecules = decoder_f(x, replicate_func(cached_smiles[-1]))
      decoder_dict["decode_molecules"] = decode_molecules
      decoder_dict["cached_smiles"] = cached_smiles
  
      return decoder_dict
  ```

  * reward_f : 生成分子打分模块； 

  ```python
  代码实例
  def reward_f(decode_molecules, cached, config):
      re_dict = dict()
      scores, cached = reward_function(decode_molecules, cached)  # (dbs * r, m)
      ......
  ```

  * selecet_f : 优质分子选择模块；

  ```python
  def selecet_f(scores, constraints, decode_molecules, cached, config, cached_smiles):
  
      choiced_idx = NSGA_II(scores, constraints, config.constraint_weights, n_pops=DEVICE_BATCH_SIZE)
     ......
  ```

  * vae_encoder : 编码模块模块； 

  ``` python
  def vae_encoder(step_it, choiced_molecules, rng_key, config, cached):
    
      mask_x = cached["mask"]  ## (dbs * r, npt)
      rope_index_x = cached["rope_index"]  ## (dbs * r, npt)
      # import ipdb
      # ipdb.set_trace() ## check here
      diffusion_time_it = config.time[step_it]
     ......
  ```

  * af_encoder_funciton : 二次编码模块； 

  ```python
  def af_encoder_funciton(x, cached):
      decode_molecules = decoder_f(x, replicate_func(cached["molecules"][-1]["smiles"]))
      scores, cached = reward_function(decode_molecules, cached)
      ......
  ```

  * save_results : 结果保存模块；

  ```python
  def save_results(cached):
         save_file = {
          "smiles": [c["smiles"] for c in cached["molecules"]],
          "scores": cached["scores"],
          "sim": cached["sim"],
          "constraints": cached["constraints"],
      }
     ......
  ```



## AI原生框架

