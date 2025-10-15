![logo](./image/logo1-256x256.png)

<div style="text-align: center;">
   <h1><p>OneScience用户手册</p>
   </h1>
       <b>v0.1.1</b>
</div>



[TOC]



# 项目介绍

OneScience是基于先进的深度学习框架打造的科学计算工具包，旨在通过一系列高度集成的组件加速科学研究和技术开发进程。该工具包包括前沿的数据集、基础模型、预训练模型以及前后处理工具，支持地球科学（气象、海洋）、生命信息（蛋白质、基因）、计算流体、工业仿真以及材料化学等多个领域的研究。

### 项目地址

https://github.com/hpccube/OneScience

### 项目架构

![OneScience项目架构图](./image/arch1.png)

# 在超算互联网使用

超算互联网地址： https://www.scnet.cn/

OneScience应用官方发布店铺：[OneScience科学智能服务](https://www.scnet.cn/ui/mall/detail/shop?id=1846026866430099458)

进入店铺主页，可以在全部商品中查找相关模型，并免费购买使用

![image-20250603191142046](./image/image-20250603191142046.png)

![image-20250603191458987](./image/image-20250603191458987.png)

商品中提供了完整的示例notebook



超算互联网AI4S介绍页面：https://www.scnet.cn/home/subject/modular/index284.html



# 自定义安装与配置

## 1. 依赖安装

python版本：python>3.8（尽量使用python3.10,目前测试基于python3.10）

DCU平台： 

1. 配置DTK环境：

   方案一：使用`module load` 直接加载DTK环境

   方案二： 在光合社区下载，下载地址： https://cancon.hpccube.com:65024/1/main/DTK-25.04 （需要在运行代码前手动加载DTK环境: `soruce {dtk目录}/env.sh`）

2. DAS软件包安装：使用pip从光合社区下载安装相关包

   `pip install https://download.sourcefind.cn:65024/directlink/4/pytorch/DAS1.5/torch-2.4.1+das.opt2.dtk2504-cp310-cp310-manylinux_2_28_x86_64.whl`

   `pip install https://download.sourcefind.cn:65024/directlink/4/vision/DAS1.5/torchvision-0.19.1+das.opt2.dtk2504-cp310-cp310-manylinux_2_28_x86_64.whl`
   
   `pip install  https://download.sourcefind.cn:65024/directlink/4/apex/DAS1.5/apex-1.4.0+das.opt2.dtk2504-cp310-cp310-manylinux_2_28_x86_64.whl`
   
   `pip install https://download.sourcefind.cn:65024/directlink/4/onnxruntime/DAS1.5/onnxruntime-1.15.0+das.opt1.dtk2504-cp310-cp310-linux_x86_64.whl`
   
   `pip install https://download.sourcefind.cn:65024/directlink/4/dgl/DAS1.5/dgl-2.2.1+das.opt1.dtk2504-cp310-cp310-manylinux_2_28_x86_64.whl`

## 2. 安装OneScience
#### 从pypi或其它公共源安装

`pip install onescience`


#### 源码安装

`pip install .`  -c constraints.txt 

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

## slurm提交测试

```

```





## AI框架支持

### Pytorch

```

```



### Jax

```

```



## 并行框架支持

### DeepSpeed



```

```



### Flax

```

```



# 多学科案例



## 地球科学（AI for Earth)

### 海洋

#### Oceancast

##### 模型简介

该项目实现海浪(海流)细时空分辨率预测，模型参照 [FourCastNet：使用自适应傅里叶神经算子的全球数据驱动高分辨率天气模型](https://arxiv.org/abs/2202.11214) 的代码构建。<br>

OceanCast 是一种全球数据驱动的海浪/海流/洋流预报模型，可提供1° 分辨率的精确超短期全球预测。

OceanCast 可准确预测高分辨率、快速时间尺度变量，例如海浪高度、海浪周期、海浪方向(海表温、海表盐、海面高度或洋流)等。

通过修改conf/oceancast.yaml中待预测的input/output_type，可切换海浪/海流/洋流预报模型

##### 模型结构

主要参考FourCastNet中基于傅里叶算子的AFNO网络结构

##### 数据集准备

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



##### 训练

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



##### 在超算互联网使用

商品地址： https://www.scnet.cn/ui/mall/detail/goods?type=software&common1=MODEL&id=1870277805564973058

##### 许可证

Oceancast 项目（包括代码和模型参数）在[Apache 2.0](https://github.com/bytedance/Protenix/blob/main/LICENSE)许可下提供，可免费用于学术研究和商业用途。

<<<<<<< HEAD


### 气象

#### FengWu

##### 模型简介

如何提高天气预报的时效和准确度，一直是业内的重点课题。随着近年来全球气候变化加剧，极端天气频发，各界对天气预报的时效和精度的期待更是与日俱增。2023年4月7日，上海人工智能实验室联合中国科学技术大学、上海交通大学、南京信息工程大学、中国科学院大气物理研究所及上海中心气象台发布全球中期天气预报大模型“风乌”。基于多模态和多任务深度学习方法构建，AI大模型“风乌”首次实现在高分辨率上对核心大气变量进行超过10天的有效预报，并在80%的评估指标上超越模型GraphCast[1]。此外，“风乌”仅需30秒即可生成未来10天全球高精度预报结果，在效率上大幅优于传统模型。

##### 模型结构

“风乌”采用多模态神经网络和多任务自动均衡权重解决多种大气变量表征和相互影响的问题。其针对的大气变量包括：位势、湿度、纬向风速、经向风速、温度以及地表等。“风乌”将这些大气变量看作多模态信息，使用多模态网络结构可以更好地处理这些信息。

研究团队从多任务问题的角度出发，自动学习每个大气变量的重要性，使得多个大气变量之间能够更好地协同优化。为了优化“风乌”的多步预测结果，研究团队提出了“缓存回放”（replay buffer）策略，减少自回归预测误差，提高长期预测的性能。

##### 数据集准备

conf/config.yaml默认为本地路径，注释后为曙光新一代机器平台(BW1000)数据集存放路径(真实ERA5数据)

若使用真实数据可将对应路径替换为config中 #后的路径

临时数据生成可通过下述python文件得到，需确认config中为本地路径、加载DTK环境以及conda环境，DTK及conda环境加载方法可参考“训练”章节内shell脚本内容。

```
python tmp_data_generation.py
```

若使用自备数据集则将路径进行对应修改

##### 训练

训练脚本中的相关参数以曙光新一代机器平台(BW1000)为例设置，例如队列名称、DTK环境、conda环境等，若在其他平台则需按照相应平台进行修改；同时，通过注释方式在底部添加天津体验区K100AI环境脚本，可通过解除注释运行。

单机单卡训练脚本运行方式如下：

```
bash train_single_node_single_device.sh
```

单机多卡训练(默认8卡)：

```
bash train_single_node_multi_device.sh
```

多机多卡训练：

```
sbatch train_via_slurm.sh
```

运行多机多卡训练前，需确保目录内有logs文件(默认没有该文件夹)

##### 推理

单机单卡推理，推理结果将存放在通目录result/下：

```
bash infer_single_node_single_device.sh
```

##### 误差计算

计算所有通道的RMSE及平均RMSE，并给出3个样本3个通道的结果图可视化：

```
python result.py
```

##### 模型快速部署测试方法

在train_fengwu.py中的第96/134行“for j, data in enumerate(train_dataloader/val_dataloader):”的下一行添加下述代码来实现快速截断，同时，将config.yaml中max_epoch设为1实现快速得到模型权重文件

```
if j == 1:
    break
```

##### 许可证

FengWu项目（包括代码和模型参数）在[Apache 2.0](https://github.com/bytedance/Protenix/blob/main/LICENSE)许可下提供，可免费用于学术研究和商业用途。



#### FourCastNet

##### 模型简介

FourCastNet 是傅立叶预报神经网络的简称，它是一个全球数据驱动天气预报模型，能以 0.25∘ 的分辨率提供准确的全球中短程预报。FourCastNet 可准确预报高分辨率、快速时间尺度的变量，如地表风速、降水和大气水汽。它对规划风能资源、预测热带气旋和大气河流等极端天气事件具有重要意义。对于大尺度变量，FourCastNet 可在短时间内达到最先进的数值天气预报（NWP）模式 ECMWF 综合预报系统（IFS）的预报精度，而对于包括降水在内的具有复杂精细尺度结构的变量，FourCastNet 的预报精度则优于 ECMWF 综合预报系统。FourCastNet 在不到 2 秒的时间内就能生成一周的预报，比 IFS 快了几个数量级。

##### 模型结构

FourCastNet使用AFNO模型。该模型网络体系结构是为高分辨率输入而设计的，以ViT为骨干网，并结合了李宗义等人提出的傅里叶神经算子(FNO)。该模型学习函数空间之间的映射，从而求解一系列非线性偏微分方程。 AFNO模型的独创性在于，它将空间混合操作转换为傅里叶变换，混合不同令牌的信息，将特征从空域转换为频域，并对频域特征应用全局可学习滤波器。空间混合复杂度有效地降低到O(NlogN)，其中N是token的数量。

##### 数据集准备

conf/config.yaml默认为本地路径，注释后为曙光新一代机器平台(BW1000)数据集存放路径(真实ERA5数据)

若使用真实数据可将对应路径替换为config中 #后的路径

临时数据生成可通过下述python文件得到，需确认config中为本地路径、加载DTK环境以及conda环境，DTK及conda环境加载方法可参考“训练”章节内shell脚本内容。

```
python tmp_data_generation.py
```

若使用自备数据集则将路径进行对应修改

##### 训练

训练脚本中的相关参数以曙光新一代机器平台(BW1000)为例设置，例如队列名称、DTK环境、conda环境等，若在其他平台则需按照相应平台进行修改；同时，通过注释方式在底部添加天津体验区K100AI环境脚本，可通过解除注释运行。

单机单卡训练脚本运行方式如下：

```
bash train_single_node_single_device.sh
```

单机多卡训练(默认8卡)：

```
bash train_single_node_multi_device.sh
```

多机多卡训练：

```
sbatch train_via_slurm.sh
```

运行多机多卡训练前，需确保目录内有logs文件(默认没有该文件夹)

##### 推理

单机单卡推理，推理结果将存放在通目录result/下：

```
bash infer_single_node_single_device.sh
```

##### 误差计算

计算所有通道的RMSE及平均RMSE，并给出3个样本3个通道的结果图可视化：

```
python result.py
```

##### 模型快速部署测试方法

在train_fourcastnet.py中的第80/108行“for j, data in enumerate(train_dataloader/val_dataloader):”的下一行添加下述代码来实现快速截断，同时，将config.yaml中max_epoch设为1实现快速得到模型权重文件

```
if j == 1:
    break
```

##### 在超算互联网使用

商品地址： https://www.scnet.cn/ui/mall/detail/goods?type=software&common1=MODEL&id=1872488521565286401&resource=MODEL

##### 许可证

FourCastNet项目（包括代码和模型参数）在[Apache 2.0](https://github.com/bytedance/Protenix/blob/main/LICENSE)许可下提供，可免费用于学术研究和商业用途。



#### Fuxi

##### 模型简介

Fuxi模型是由复旦大学的研究人员开发的一个基于数据驱动的全球天气预报模型，它摒弃了传统复杂的微分方程，转而通过多阶段机器学习架构，可提供15天的全球预报。时间分辨率为6小时，空间分辨率为0.25°，相当于赤道附近约25公里 x 25公里的范围，使用ECMWF39年的ERA5再分析数据集训练，在15天预报尺度上实现了效率与精度的双重突破。

##### 模型结构

基本的伏羲模型体系结构由三个主要组件组成，Cube Embedding、U-Transformer(Swin-Transformer)和全连接层。输入数据结合了上层空气和地表变量，并创建了一个维度为69×720×1440的数据立方体，以一个时间步作为一个step。高维输入数据通过联合时空Cube Embedding进行维度缩减，转换为C×180×360。Cube Embedding的主要目的是减少输入数据的时空维度，减少冗余信息。随后，U-Transformer处理嵌入数据，并使用简单的全连接层进行预测，输出首先被重塑为69×720×1440。

##### 数据集准备

conf/config.yaml默认为本地路径，注释后为曙光新一代机器平台(BW1000)数据集存放路径(真实ERA5数据，暂时未提供fuxi所需全量数据)

若使用真实数据可将对应路径替换为config中 #后的路径

临时数据生成可通过下述python文件得到，需确认config中为本地路径、加载DTK环境以及conda环境，DTK及conda环境加载方法可参考“训练”章节内shell脚本内容。

```
python tmp_data_generation.py
```

若使用自备数据集则将路径进行对应修改

##### 训练

训练脚本中的相关参数以曙光新一代机器平台(BW1000)为例设置，例如队列名称、DTK环境、conda环境等，若在其他平台则需按照相应平台进行修改；同时，通过注释方式在底部添加天津体验区K100AI环境脚本，可通过解除注释运行。

fuxi分为4个版本，**base、short、medium、以及long**，分别对应单步预测、短期(5天)预测、中期(10天)预测、长期(15天)预测。

其中，base版本使用t和t+1时刻预测t+2时刻，short版本则是通过t和t+1预测t+2后，通过t+1和t+2预测值迭代预测t+3，以此迭代到t+23时刻(默认时间分辨率为6小时，20时刻共5天)；

medium版本使用的输入数据通过short预测得到，即通过short预测到t+23、t+24作为输入，预测t+25，以此迭代到t+46(共5天)；

long版本使用的输入数据通过medium得到，随后进行迭代预测。

short、medium、long微调时与graphcast同样，不断改变输入步长进行微调，以short为例，通过将迭代预测步长从2缓慢增长到12(即每次以第几步为最终目标)，再跳跃至20，实现微调，medium和long同理。

因此fuxi的整个训练流程与其他模型有所差异，具体顺序如下：

**训练base模型--->微调short模型--->推理short模型--->微调medium模型--->推理medium模型--->微调long模型--->推理long模型**；

**base模型推理**只需安排在训练base模型之后即可，与其他微调模型无必要先后顺序；

所有训练(微调)脚本被整合在同一个脚本中，根据单机单卡(train_single_node_single_device.sh)、单机多卡(train_single_node_multi_device.sh)以及集群训练(train_via_slurm.sh)分为3个文件，每个文件末尾为4个训练文件，执行方式如下：

单机单卡训练脚本运行方式如下：

```
bash train_single_node_single_device.sh
```

单机多卡训练(默认8卡)：

```
bash train_single_node_multi_device.sh
```

多机多卡训练：

```
sbatch train_via_slurm.sh
```

运行多机多卡训练前，需确保目录内有logs文件(默认没有该文件夹)

##### 推理

fuxi推理需要按照一定顺序，具体参考上一节的顺序介绍，推理脚本末尾同样包含4个文件，按照先后顺序执行即可；

单机单卡推理，推理结果将存放在通目录result/下：

```
bash infer_single_node_single_device.sh
```

##### 误差计算

base模型的误差可以通过下述脚本计算，方法为计算所有通道的RMSE及平均RMSE，并给出3个样本3个通道的结果图可视化：

```
python result.py
```

short、medium、long微调模型的误差通过result_three_mode.py计算，同样给出所有通道的RMSE及平均RMSE，并给出3个样本3个通道的结果图可视化：

```
python result_three_mode.py
```

##### 模型快速部署测试方法

在train_fuxi_base.py中的第90/116行“for j, data in enumerate(train_dataloader/val_dataloader):”的下一行添加下述代码来实现快速截断，同时，将config.yaml中max_epoch设为1实现快速得到模型权重文件，另外3个训练文件参考修改。

```
if j == 1:
    break
```

##### 许可证

Fuxi项目（包括代码和模型参数）在[Apache 2.0](https://github.com/bytedance/Protenix/blob/main/LICENSE)许可下提供，可免费用于学术研究和商业用途。


=======
### 气象（格式： H3)
>>>>>>> new_manual-biao

#### GraphCast 

##### 模型简介 

Graphcast是谷歌Deepmind提出的一种用于全球中期天气预报的的方法，同时支持包括预测热带气旋路径、大气河流和极端气温在内的应用。该模型将地球天气的两个最新状态(当前时间和六个小时前)作为输入，并预测六小时后的天气状态。一个单独的天气状态由一个0.25维度/经度网格(721x1440)表示，这相当于赤道上大约28x28公里的分辨率，其中每个网格点代表一组地面和大气变量。本项目是利用torch框架对GraphCast的重构版本，主要用于模型训练。

##### 模型结构 

Graphcast是一种基于机器学习的天气预报大模型，性能优于世界上最准确的机器学习天气预报系统。Deepmind以编码-处理-解码的方式使用图神经网络(Graph Neural Network，GNN)来创建一个自回归模型。 Graphcast三阶段模拟过程如下： 1）第一阶段：编码阶段基于单个GNN将输入网格上表示为节点属性的变量映射到多网格图表示上的学习节点。 2）第二阶段：处理器阶段使用16个非共享GNN层来在多网格上执行学习信息传递，使得能够以很少的消息传递步骤进行有效的本地和远程信息传递。 3）第三阶段：解码器将来自多网格表示的第二阶段最终学习到的特征映射回纬度-经度网格，与第一阶段类似使用单个GNN层，并将输出预测作为残差更新最新的输入状态。

##### 数据集准备 

<<<<<<< HEAD
conf/config.yaml默认为本地路径，注释后为曙光新一代机器平台(BW1000)数据集存放路径(真实ERA5数据)

若使用真实数据可将对应路径替换为config中 #后的路径

临时数据生成可通过下述python文件得到，需确认config中为本地路径、加载DTK环境以及conda环境，DTK及conda环境加载方法可参考“训练”章节内shell脚本内容。

```
python tmp_data_generation.py
```

若使用自备数据集则将路径进行对应修改
=======
曙光新一代机器平台数据集统一存放在 =  /public/onestore/onedatasets/ERA5

天津体验区统一存放在 = /work/home/onescience2025/osdatasets/graphcast/

用户如自备数据，则需在conf/config.yaml中指定数据路径，下述路径具体包含内容为：

```
stats_dir: #均值、标准差
static_dataset_path: #地势、海洋陆地掩码等
checkpoint_dir: #模型文件存储路径
train_data_dir: #训练集
val_data_dir: #验证集
test_data_dir: #推理集
```

在训练阶段数据集目录内需确保存在stats、static、train、val文件夹；

在推理阶段数据集目录内需确保存在stats、static、test文件夹；
>>>>>>> new_manual-biao

首先需要运行compute_time_diff_std.py以及get_data_json.py在目录下得到time_diff_mean.npy、time_diff_std.npy以及data.json，命令参考如下：

```
python compute_time_diff_std.py
python get_data_json.py
```

<<<<<<< HEAD
##### 训练

训练脚本中的相关参数以曙光新一代机器平台(BW1000)为例设置，例如队列名称、DTK环境、conda环境等，若在其他平台则需按照相应平台进行修改；同时，通过注释方式在底部添加天津体验区K100AI环境脚本，可通过解除注释运行。

单机单卡训练脚本运行方式如下：
=======
##### 训练 

用户如需指定可用卡号，需在终端内根据下述命令指定可用卡号(以使用0号卡和2、3号卡为例，展示2个示例命令)，随后再通过sh脚本进行单机单卡、单机多卡以及多机多卡训练；

```
export HIP_VISIBLE_DEVICES=0
export HIP_VISIBLE_DEVICES=2,3
```

单机单卡训练：
>>>>>>> new_manual-biao

```
bash train_single_node_single_device.sh
```

<<<<<<< HEAD
单机多卡训练(默认8卡)：
=======
单机多卡训练(默认4卡，可将--nproc_per_node=4中的4改为需要卡数即可)：
>>>>>>> new_manual-biao

```
bash train_single_node_multi_device.sh
```

多机多卡训练：

```
sbatch train_via_slurm.sh
```

运行多机多卡训练前，需确保目录内有logs文件(默认没有该文件夹)

<<<<<<< HEAD
=======
默认每个节点有4卡，不同集群可以修改#SBATCH --gres=dcu:4数量、export HIP_VISIBLE_DEVICES=0,1,2,3可见卡数以及torchrun中的--nproc_per_node=4数量；

>>>>>>> new_manual-biao
##### 微调

Graphcast训练模式为训练+微调，微调阶段通过修改预测迭代步长实现更准确的长期预测，如需进行微调，必须通过训练得到checkpoints/graphcast.pth权重文件。

单机单卡微调：

```
bash finetune_single_node_single_device.sh
```

单机多卡微调(默认4卡)：

```
bash finetune_single_node_multi_device.sh
```

多机多卡微调：

```
sbatch finetune_via_slurm.sh
```

运行多机多卡微调前，需确保模型经过训练且保存过checkpoints/graphcast.pth，同时，使用slurm系统需确保目录内有logs文件(默认没有该文件夹)

##### 推理

单机单卡推理，推理结果将存放在目录result/下，如需进行推理，则需要进行微调得到checkpoints/graphcast_finetune.pth，若不进行微调，可通过修改推理代码中加载的权重文件名称，来获取训练阶段得到的权重进行推理：

```
bash infer_single_node_single_device.sh
```

误差计算，计算所有通道的RMSE及平均RMSE，并给出3个样本3个通道的结果图可视化，可视化结果在result/*.png：

```
python result.py
```

##### 模型快速部署测试方法

<<<<<<< HEAD
在train_graphcast.py中的第165行“for j, data in enumerate(/val_dataloader):”的下一行添加下述代码来实现快速截断，同时，在223行is_save_ckp = True后追加一行exit()实现退出。

finetune_graphcast.py同理进行截断。

```
if j == 1:
    break
=======
本节提供随机数据生成，便于用户快速部署模型，进行训练-微调-推理测试。

训练时间较长，若想快速测试模型的训练-微调-推理过程，可在train_graphcast.py以及finetune_graphcast.py的下面部分进行临时断点，请注意该方法仅为快速保存权重用于后续测试，两个文件类似，按照下面定位位置即可。

```
train文件
......
print_length = 1  # also can set it to 'len(train_dataloader) // 64'
epoch_start_time = time.perf_counter()

for epoch in range(cfg.num_iters_step1 + cfg.num_iters_step2):
......
......
        if (i + 1) % cfg.val_freq == 0:
            graphcast_model.eval()
            valid_loss = 0.0
            with torch.no_grad():
                val_batch_time = time.perf_counter()
                for j, data in enumerate(val_dataloader):
                    ##  加入该break语句
                    if j == 1:
                        break
                    invar = data[0].to(device=local_rank)
                    outvar = data[1].to(device=local_rank)
......
......
		valid_loss /= len(val_dataloader)
                    is_save_ckp = False
                    if valid_loss < best_valid_loss:
                        best_valid_loss = valid_loss
                        best_loss_epoch = i
                        world_rank == 0 and save_checkpoint(graphcast_model,
                                                            optimizer,
                                                            scheduler,
                                                            best_valid_loss,
                                                            best_loss_epoch,
                                                            cfg.checkpoint_dir)
                        is_save_ckp = True
                        ## 加入该exit退出语句
                        exit()
                        if world_rank == 0:
                            logger.info(f"Best loss at Minibatch: {i + 1}" + (", saving checkpoint" if is_save_ckp else ""))
......
......
```

数据生成方法如下，

```
import numpy as np
import h5py
import os
import sys
import xarray as xr
from onescience.utils.fcn.YParams import YParams
SHAPE, CHUNKS, DTYPE = (30, 69, 721, 1440), (1, 1, 721, 1440), "float32"
# 69可以自行设置，原始模型为83，该数字要与config中channels的数量对应即可
def create_h5_files():
    for i in range(2):
        filename = f"{cfg.train_data_dir}/{2000+i}.h5"
        with h5py.File(filename, "w") as f:
            f.create_dataset("fields", SHAPE, DTYPE, chunks=CHUNKS, data=np.random.randn(*SHAPE).astype(DTYPE))
        print(f"生成文件: {filename}")

    filename = f"{cfg.val_data_dir}/2003.h5"
    with h5py.File(filename, "w") as f:
        f.create_dataset("fields", SHAPE, DTYPE, chunks=CHUNKS, data=np.random.randn(*SHAPE).astype(DTYPE))
    print(f"生成文件: {filename}")

    filename = f"{cfg.test_data_dir}/2004.h5"
    with h5py.File(filename, "w") as f:
        f.create_dataset("fields", SHAPE, DTYPE, chunks=CHUNKS, data=np.random.randn(*SHAPE).astype(DTYPE))
    print(f"生成文件: {filename}")


def get_stats():
    # 生成随机数组，第2个维度的69要与上面的第2个维度保持一致即可
    arr = np.random.randn(1, 69, 1, 1).astype(np.float32)
    # 保存数据
    np.save(f'{cfg.stats_dir}/global_stds.npy', arr)
    np.save(f'{cfg.stats_dir}/global_means.npy', arr)

    print(f"已保存到 stats 目录,shape: {arr.shape}, dtype: {arr.dtype}")

def get_data(var, name):
    ds = xr.Dataset(
        data_vars={
            f"{var}": (("valid_time", "latitude", "longitude"),
                np.random.rand(1, 721, 1440).astype(np.float32))
        },
        coords={
            "valid_time": ["2015-12-31"],
            "latitude": np.linspace(90, -90, 721, dtype=np.float64),
            "longitude": np.linspace(0, 359.75, 1440, dtype=np.float64),
            "number": 0,
            "expver": "",
        },
        attrs={
            "GRIB_centre": "ecmf",
            "GRIB_centreDescription": "European Centre for Medium-Range Weather Forecasts",
            "GRIB_subCentre": "0",
            "Conventions": "CF-1.7",
            "institution": "European Centre for Medium-Range Weather Forecasts",
            "history": "Generated manually",
        }
    )

    ds.to_netcdf(f"{cfg.static_dataset_path}/{name}.nc")



if __name__ == "__main__":
    current_path = os.getcwd()
    sys.path.append(current_path)

    config_file_path = os.path.join(current_path, 'conf/config.yaml')
    # 在测试其他模型时，graphcast需要修改为config中对应名称
    cfg = YParams(config_file_path, 'graphcast')

    create_h5_files()

    get_stats()

    get_data('z', 'geopotential')
    get_data('lsm', 'land_sea_mask')
>>>>>>> new_manual-biao
```

##### 许可证 (格式：H5)

Graphcast项目（包括代码和模型参数）在[Apache 2.0](https://github.com/bytedance/Protenix/blob/main/LICENSE)许可下提供，可免费用于学术研究和商业用途。

<<<<<<< HEAD

=======
#### FourCastNet

##### 模型简介

FourCastNet 是傅立叶预报神经网络的简称，它是一个全球数据驱动天气预报模型，能以 0.25∘ 的分辨率提供准确的全球中短程预报。FourCastNet 可准确预报高分辨率、快速时间尺度的变量，如地表风速、降水和大气水汽。它对规划风能资源、预测热带气旋、热带气旋和大气河流等极端天气事件具有重要意义。对于大尺度变量，FourCastNet 可在短时间内达到最先进的数值天气预报（NWP）模式 ECMWF 综合预报系统（IFS）的预报精度，而对于包括降水在内的具有复杂精细尺度结构的变量，FourCastNet 的预报精度则优于 ECMWF 综合预报系统。FourCastNet 在不到 2 秒的时间内就能生成一周的预报，比 IFS 快了几个数量级。

##### 模型结构

FourCastNet使用AFNO模型。该模型网络体系结构是为高分辨率输入而设计的，以ViT为骨干网，并结合了李宗义等人提出的傅里叶神经算子(FNO)。该模型学习函数空间之间的映射，从而求解一系列非线性偏微分方程。 AFNO模型的独创性在于，它将空间混合操作转换为傅里叶变换，混合不同令牌的信息，将特征从空域转换为频域，并对频域特征应用全局可学习滤波器。空间混合复杂度有效地降低到O(NlogN)，其中N是token的数量。

##### 数据集准备

曙光新一代机器平台数据集统一存放在 =  /public/onestore/onedatasets/ERA5

天津体验区统一存放在 = /work/home/onescience2025/osdatasets/FourcastNet/

用户如自备数据，则需在conf/config.yaml中指定数据路径，下述路径具体包含内容为：

```
stats_dir: #均值、标准差

checkpoint_dir: #模型文件存储路径
train_data_dir: #训练集
val_data_dir: #验证集
test_data_dir: #推理集
```

在训练阶段数据集目录内需确保存在stats、train、val文件夹；

在推理阶段数据集目录内需确保存在stats、test文件夹；

##### 训练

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

##### 推理

单机单卡推理，推理结果将存放在通目录result/下：

```
bash infer_single_node_single_device.sh
```

误差计算，计算所有通道的RMSE及平均RMSE，并给出3个样本3个通道的结果图可视化：

```
python result.py
```
##### 模型快速部署测试方法

本节提供随机数据生成，便于用户快速部署模型，进行训练-推理测试。

```
import numpy as np
import h5py
import os
import sys
from onescience.utils.fcn.YParams import YParams

SHAPE, CHUNKS, DTYPE = (30, 20, 721, 1440), (1, 1, 721, 1440), "float32"
# 20可以自行设置，该数字要与config中channels的数量对应即可
def create_h5_files():
    for i in range(2):
        filename = f"{cfg.train_data_dir}/{2000+i}.h5"
        with h5py.File(filename, "w") as f:
            f.create_dataset("fields", SHAPE, DTYPE, chunks=CHUNKS, data=np.random.randn(*SHAPE).astype(DTYPE))
        print(f"生成文件: {filename}")

    filename = f"{cfg.val_data_dir}/2003.h5"
    with h5py.File(filename, "w") as f:
        f.create_dataset("fields", SHAPE, DTYPE, chunks=CHUNKS, data=np.random.randn(*SHAPE).astype(DTYPE))
    print(f"生成文件: {filename}")

    filename = f"{cfg.test_data_dir}/2004.h5"
    with h5py.File(filename, "w") as f:
        f.create_dataset("fields", SHAPE, DTYPE, chunks=CHUNKS, data=np.random.randn(*SHAPE).astype(DTYPE))
    print(f"生成文件: {filename}")


def get_stats():
    # 生成随机数组，第2个维度的20要与上面的第2个维度保持一致即可
    arr = np.random.randn(1, 20, 1, 1).astype(np.float32)
    # 保存数据
    np.save(f'{cfg.stats_dir}/global_stds.npy', arr)
    np.save(f'{cfg.stats_dir}/global_means.npy', arr)

    print(f"已保存到 stats 目录,shape: {arr.shape}, dtype: {arr.dtype}")


if __name__ == "__main__":
    current_path = os.getcwd()
    sys.path.append(current_path)

    config_file_path = os.path.join(current_path, 'conf/config.yaml')
    # fourcastnet
    cfg = YParams(config_file_path, 'fourcastnet')

    create_h5_files()

    get_stats()
```

**模型保存：**

修改conf/config.yaml文件中max_epoch为1，该方法用于快速测试训练流程及权重保存方法，便于后续推理测试。
``` 
max_epoch: 1 
```
单机单卡训练一轮，此步骤只为保存模型文件；
```
bash train_single_node_single_device.sh
```

**推理测试：**

本方法除测试推理代码外，还提供耗时统计功能。

单机单卡推理，推理结果将存放在通目录result/下；

在inference.py中对代码做如下修改以统计推理耗时，其中包括总耗时和DCU计算耗时；

```
import time                      # 1.添加代码
start_time =time.perf_counter()  # 1.添加代码

import torch
import os

... ...

fourcastnet_model.eval()

DCU_TIME = 0 # 2.添加代码


with torch.no_grad():
    for j, data in enumerate(test_dataloader):
        invar = data[0].to("cuda:0", dtype=torch.float32)
        outvar = data[1].to("cuda:0", dtype=torch.float32)
        invar = invar[:, :, :-1, :]
        outvar = outvar[:, :, :-1, :]

        st = time.perf_counter()             # 3.添加代码
        outvar_pred = fourcastnet_model(invar)
        DCU_TIME += time.perf_counter()- st  # 4.添加代码
        
        print(f'infer process: {j+1}/{len(test_dataloader)}')
        # pred.append(outvar_pred.cpu().numpy())  # 5.注释代码
        # label.append(outvar.cpu().numpy())      # 5.注释代码


print(f'total DCU time cost {DCU_TIME : .4f}')        # 6.添加代码
end_time = time.perf_counter()                        # 6.添加代码
print(f'total time cost {end_time - start_time:.4f}') # 6.添加代码

# 7.注释代码     
# pred = np.concatenate(pred, axis=0)
# label = np.concatenate(label, axis=0)
# print(pred.shape, label.shape)
# os.makedirs('result/', exist_ok=True)
# np.save("result/pred", pred)
# np.save("result/label", label)
```

运行推理脚本
```
bash infer_single_node_single_device.sh
```
##### 在超算互联网使用

商品地址： https://www.scnet.cn/ui/mall/detail/goods?type=software&common1=MODEL&id=1872488521565286401&resource=MODEL

##### 许可证

FourCastNet项目（包括代码和模型参数）在[Apache 2.0](https://github.com/bytedance/Protenix/blob/main/LICENSE)许可下提供，可免费用于学术研究和商业用途。
>>>>>>> new_manual-biao

#### NowcastNet



#### Pangu-Weather

##### 模型简介

华为云盘古气象大模型是首个精度超过传统数值预报方法的AI模型，速度相比传统数值预报提速10000倍以上。目前，盘古气象大模型能够提供全球气象秒级预报，其气象预测结果包括位势、湿度、风速、温度、海平面气压等，可以直接应用于多个气象研究细分场景，欧洲中期预报中心和中央气象台等都在实测中发现盘古预测的优越性。

##### 模型结构

使用引入地球坐标的3D Transformer、Swin transformer以加速计算过程并且减少了网络深度和宽度以适配硬件。

##### 数据集准备

<<<<<<< HEAD
onf/config.yaml默认为本地路径，注释后为曙光新一代机器平台(BW1000)数据集存放路径(真实ERA5数据)

若使用真实数据可将对应路径替换为config中 #后的路径

临时数据生成可通过下述python文件得到，需确认config中为本地路径、加载DTK环境以及conda环境，DTK及conda环境加载方法可参考“训练”章节内shell脚本内容。

```
python tmp_data_generation.py
```

若使用自备数据集则将路径进行对应修改

##### 训练

训练脚本中的相关参数以曙光新一代机器平台(BW1000)为例设置，例如队列名称、DTK环境、conda环境等，若在其他平台则需按照相应平台进行修改；同时，通过注释方式在底部添加天津体验区K100AI环境脚本，可通过解除注释运行。

单机单卡训练脚本运行方式如下：
=======
曙光新一代机器平台数据集统一存放在 =  /public/onestore/onedatasets/ERA5

天津体验区统一存放在 = /work/home/onescience2025/osdatasets/pangu_weather/dataset 

用户如自备数据，则需在conf/config.yaml中指定数据路径，下述路径具体包含内容为：

```
stats_dir: #均值、标准差
mask_dir: #陆地掩码
checkpoint_dir: #模型文件存储路径
train_data_dir: #训练集
val_data_dir: #验证集
test_data_dir: #推理集
```

在训练阶段数据集目录内需确保存在static、stats、train、val四个文件夹；

在推理阶段数据集目录内需确保存在static、stats、test三个文件夹；

执行训练过程前，先通过"python get_stas.py"获取均值、标准差文件用于后续归一化(推理过程也需确保存在这两个文件)；

##### 训练



用户如需指定可用卡号，需在终端内根据下述命令指定可用卡号(以使用0号卡和2、3号卡为例，展示2个示例命令)，随后再通过sh脚本进行单机单卡、单机多卡以及多机多卡训练；

```
export HIP_VISIBLE_DEVICES=0
export HIP_VISIBLE_DEVICES=2,3
```

单机单卡训练：
>>>>>>> new_manual-biao

```
bash train_single_node_single_device.sh
```

<<<<<<< HEAD
单机多卡训练(默认8卡)：
=======
单机多卡训练(默认4卡，可将--nproc_per_node=4中的4改为需要卡数即可)：
>>>>>>> new_manual-biao

```
bash train_single_node_multi_device.sh
```

多机多卡训练：

```
sbatch train_via_slurm.sh
```

运行多机多卡训练前，需确保目录内有logs文件(默认没有该文件夹)

<<<<<<< HEAD
=======
默认每个节点有4卡；

通过修改#SBATCH -N 后面的数字指定节点数，下面以8个节点为例，每个节点4卡，共32卡；

若没有该文件，则参考下述命令手动创建即可；

conda激活的环境需自行指定。

```
#!/bin/bash
#SBATCH -p k100ai
#SBATCH -N 8
#SBATCH --gres=dcu:4
#SBATCH --cpus-per-task=32
#SBATCH --ntasks-per-node=1
#SBATCH -J pangu_weather
#SBATCH -o logs/%j.out
#SBATCH -e logs/%j.out

unset ROCBLAS_TENSILE_LIBPATH
echo "START TIME: $(date)"

module purge

source ~/conda.env
conda activate pangu_weather
module load compiler/dtk/25.04

which python
which hipcc

export NCCL_IB_HCA=mlx5_0
export NCCL_SOCKET_IFNAME=ib0
export HSA_FORCE_FINE_GRAIN_PCIE=1
export OMP_NUM_THREADS=1
export HIP_VISIBLE_DEVICES=0,1,2,3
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
            train_pangu_era5.py
```

单机单卡推理，推理结果将存放在通目录result/下：

```
python inference.py
```

误差计算，计算所有通道的RMSE及平均RMSE，并给出3个样本3个通道的结果图可视化：

```
python result.py
```

##### 在超算互联网使用

商品地址：暂未上线

##### 许可证

Pangu_weather项目（包括代码和模型参数）在[Apache 2.0](https://github.com/bytedance/Protenix/blob/main/LICENSE)许可下提供，可免费用于学术研究和商业用途。



#### FengWu

##### 模型简介

如何提高天气预报的时效和准确度，一直是业内的重点课题。随着近年来全球气候变化加剧，极端天气频发，各界对天气预报的时效和精度的期待更是与日俱增。2023年4月7日，上海人工智能实验室联合中国科学技术大学、上海交通大学、南京信息工程大学、中国科学院大气物理研究所及上海中心气象台发布全球中期天气预报大模型“风乌”。基于多模态和多任务深度学习方法构建，AI大模型“风乌”首次实现在高分辨率上对核心大气变量进行超过10天的有效预报，并在80%的评估指标上超越模型GraphCast[1]。此外，“风乌”仅需30秒即可生成未来10天全球高精度预报结果，在效率上大幅优于传统模型。



##### 模型结构

“风乌”采用多模态神经网络和多任务自动均衡权重解决多种大气变量表征和相互影响的问题。其针对的大气变量包括：位势、湿度、纬向风速、经向风速、温度以及地表等。“风乌”将这些大气变量看作多模态信息，使用多模态网络结构可以更好地处理这些信息。

研究团队从多任务问题的角度出发，自动学习每个大气变量的重要性，使得多个大气变量之间能够更好地协同优化。为了优化“风乌”的多步预测结果，研究团队提出了“缓存回放”（replay buffer）策略，减少自回归预测误差，提高长期预测的性能。

##### 数据集准备

曙光新一代机器平台数据集统一存放在 =  /public/onestore/onedatasets/ERA5

天津体验区统一存放在 = /work/home/onescience2025/osdatasets/FengWu/

用户如自备数据，则需在conf/config.yaml中指定数据路径，下述路径具体包含内容为：

```
stats_dir: #均值、标准差

checkpoint_dir: #模型文件存储路径
train_data_dir: #训练集
val_data_dir: #验证集
test_data_dir: #推理集
```

在训练阶段数据集目录内需确保存在stats、train、val文件夹；

在推理阶段数据集目录内需确保存在stats、test文件夹；

##### 训练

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

>>>>>>> new_manual-biao
##### 推理

单机单卡推理，推理结果将存放在通目录result/下：

```
bash infer_single_node_single_device.sh
```

<<<<<<< HEAD
##### 误差计算

计算所有通道的RMSE及平均RMSE，并给出3个样本3个通道的结果图可视化：
=======
误差计算，计算所有通道的RMSE及平均RMSE，并给出3个样本3个通道的结果图可视化：

```
python result.py
```

##### 模型快速部署测试方法

本节提供随机数据生成，便于用户快速部署模型，进行训练-推理测试。

```
import numpy as np
import h5py
import os
import sys
from onescience.utils.fcn.YParams import YParams

SHAPE, CHUNKS, DTYPE = (30, 189, 721, 1440), (1, 189, 721, 1440), "float32"
def create_h5_files():
    for i in range(2):
        filename = f"{cfg.train_data_dir}/{2000+i}.h5"
        with h5py.File(filename, "w") as f:
            f.create_dataset("fields", SHAPE, DTYPE, chunks=CHUNKS, data=np.random.randn(*SHAPE).astype(DTYPE))
        print(f"生成文件: {filename}")

    filename = f"{cfg.val_data_dir}/2003.h5"
    with h5py.File(filename, "w") as f:
        f.create_dataset("fields", SHAPE, DTYPE, chunks=CHUNKS, data=np.random.randn(*SHAPE).astype(DTYPE))
    print(f"生成文件: {filename}")

    filename = f"{cfg.test_data_dir}/2004.h5"
    with h5py.File(filename, "w") as f:
        f.create_dataset("fields", SHAPE, DTYPE, chunks=CHUNKS, data=np.random.randn(*SHAPE).astype(DTYPE))
    print(f"生成文件: {filename}")


def get_stats():
    arr = np.random.randn(1, 189, 1, 1).astype(np.float32)
    # 保存数据
    np.save(f'{cfg.stats_dir}/global_stds.npy', arr)
    np.save(f'{cfg.stats_dir}/global_means.npy', arr)

    print(f"已保存到 stats 目录,shape: {arr.shape}, dtype: {arr.dtype}")


if __name__ == "__main__":
    current_path = os.getcwd()
    sys.path.append(current_path)

    config_file_path = os.path.join(current_path, 'conf/config.yaml')
    # fourcastnet
    cfg = YParams(config_file_path, 'fourcastnet')

    create_h5_files()

    get_stats()
```

**模型保存：**

修改conf/config.yaml文件中max_epoch为1，该方法用于快速测试训练流程及权重保存方法，便于后续推理测试。

``` 
max_epoch: 1 
```

单机单卡训练一轮，此步骤只为保存模型文件；

```
bash train_single_node_single_device.sh
```

##### 许可证

FengWu项目（包括代码和模型参数）在[Apache 2.0](https://github.com/bytedance/Protenix/blob/main/LICENSE)许可下提供，可免费用于学术研究和商业用途。



#### Fuxi

##### 模型简介

Fuxi模型是由复旦大学的研究人员开发的一个基于数据驱动的全球天气预报模型，它摒弃了传统复杂的微分方程，转而通过多阶段机器学习架构，可提供15天的全球预报。时间分辨率为6小时，空间分辨率为0.25°，相当于赤道附近约25公里 x 25公里的范围，使用ECMWF39年的ERA5再分析数据集训练，在15天预报尺度上实现了效率与精度的双重突破。

##### 模型结构

基本的伏羲模型体系结构由三个主要组件组成，Cube Embedding、U-Transformer(Swin-Transformer)和全连接层。输入数据结合了上层空气和地表变量，并创建了一个维度为69×720×1440的数据立方体，以一个时间步作为一个step。高维输入数据通过联合时空Cube Embedding进行维度缩减，转换为C×180×360。Cube Embedding的主要目的是减少输入数据的时空维度，减少冗余信息。随后，U-Transformer处理嵌入数据，并使用简单的全连接层进行预测，输出首先被重塑为69×720×1440。

##### 数据集准备

曙光新一代机器平台数据集统一存放在 =  /public/onestore/onedatasets/ERA5

天津体验区统一存放在 = /work/home/onescience2025/osdatasets/Fuxi/

用户如自备数据，则需在conf/config.yaml中指定数据路径，下述路径具体包含内容为：

```
stats_dir: #均值、标准差

checkpoint_dir: #模型文件存储路径
train_data_dir: #训练集
val_data_dir: #验证集
test_data_dir: #推理集
```

##### 训练

用户如需指定可用卡号，需在终端内根据下述命令指定可用卡号(以使用0号卡和2、3号卡为例，展示2个示例命令)，随后再通过sh脚本进行单机单卡、单机多卡以及多机多卡训练；

```
export HIP_VISIBLE_DEVICES=0
export HIP_VISIBLE_DEVICES=2,3
```

fuxi分为4个版本，base、short、medium、以及long，分别对应单步预测、短期(5天)预测、中期(10天)预测、长期(15天)预测。

其中，base版本使用t和t+1时刻预测t+2时刻，short版本则是通过t和t+1预测t+2后，通过t+1和t+2预测值迭代预测t+3，以此迭代到t+23时刻(默认时间分辨率为6小时，20时刻共5天)；

medium版本使用的输入数据通过short预测得到，即通过short预测到t+23、t+24作为输入，预测t+25，以此迭代到t+46(共5天)；

long版本使用的输入数据通过medium得到，随后进行迭代预测。

short、medium、long微调时与graphcast同样，不断改变输入步长进行微调，以short为例，通过将迭代预测步长从2缓慢增长到12(即每次以第几步为最终目标)，再跳跃至20，实现微调，medium和long同理。

因此fuxi的整个训练流程与其他模型有所差异，具体顺序如下：

**训练base模型--->微调short模型--->推理short模型--->微调medium模型--->推理medium模型--->微调long模型--->推理long模型**；

base模型推理只需安排在训练base模型之后即可，无必要顺序；

所有训练(微调)脚本整合在一起，根据单机单卡(train_single_node_single_device.sh)、单机多卡(train_single_node_multi_device.sh)以及集群训练(train_via_slurm.sh)分为3个文件，执行方式如下：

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

通过修改#SBATCH -N 后面的数字指定节点数；

在3个训练脚本末尾均包含4个训练py文件，按照顺序依次执行并注释其余3个文件名即可；

默认提供的脚本中以训练base文件为例，注释其余3个训练脚本。



##### 推理

fuxi推理需要按照一定顺序，具体参考上一节的顺序介绍，推理脚本末尾同样包含4个文件，按照先后顺序执行即可；

单机单卡推理，推理结果将存放在通目录result/下：

```
bash infer_single_node_single_device.sh
```

##### 误差计算

base模型的误差可以通过下述脚本计算，方法为计算所有通道的RMSE及平均RMSE，并给出3个样本3个通道的结果图可视化：
>>>>>>> new_manual-biao

```
python result.py
```

<<<<<<< HEAD
##### 模型快速部署测试方法

在train_pan gu.py中的第87/129行“for j, data in enumerate(train_dataloader/val_dataloader):”的下一行添加下述代码来实现快速截断，同时，将config.yaml中max_epoch设为1实现快速得到模型权重文件

```
if j == 1:
    break
=======
short、medium、long微调模型的误差通过result_three_mode.py计算，同样给出所有通道的RMSE及平均RMSE，并给出3个样本3个通道的结果图可视化：

```
python result_three_mode.py
```



##### 模型快速部署测试方法

本节提供随机数据生成，便于用户快速部署模型，进行训练-推理测试。

```
import numpy as np
import h5py
import os
import sys
from onescience.utils.fcn.YParams import YParams

SHAPE, CHUNKS, DTYPE = (120, 70, 721, 1440), (1, 70, 721, 1440), "float32"
def create_h5_files():
    for i in range(2):
        filename = f"{cfg.train_data_dir}/{2000+i}.h5"
        with h5py.File(filename, "w") as f:
            f.create_dataset("fields", SHAPE, DTYPE, chunks=CHUNKS, data=np.random.randn(*SHAPE).astype(DTYPE))
        print(f"生成文件: {filename}")

    filename = f"{cfg.val_data_dir}/2003.h5"
    with h5py.File(filename, "w") as f:
        f.create_dataset("fields", SHAPE, DTYPE, chunks=CHUNKS, data=np.random.randn(*SHAPE).astype(DTYPE))
    print(f"生成文件: {filename}")

    filename = f"{cfg.test_data_dir}/2004.h5"
    with h5py.File(filename, "w") as f:
        f.create_dataset("fields", SHAPE, DTYPE, chunks=CHUNKS, data=np.random.randn(*SHAPE).astype(DTYPE))
    print(f"生成文件: {filename}")


def get_stats():
    arr = np.random.randn(1, 70, 1, 1).astype(np.float32)
    # 保存数据
    np.save(f'{cfg.stats_dir}/global_stds.npy', arr)
    np.save(f'{cfg.stats_dir}/global_means.npy', arr)

    print(f"已保存到 stats 目录,shape: {arr.shape}, dtype: {arr.dtype}")


if __name__ == "__main__":
    current_path = os.getcwd()
    sys.path.append(current_path)

    config_file_path = os.path.join(current_path, 'conf/config.yaml')
    # fourcastnet
    cfg = YParams(config_file_path, 'fourcastnet')

    create_h5_files()

    get_stats()
```

生成数据后，由于训练+微调模型较多，下面按照执行顺序提供快速部署测试方法，主要依赖break断点退出来加速整个过程。

在train_fuxi_base.py的100行以及130行附近加入break，在160行附近加入exit()退出函数，能够检测训练正常进行以及快速跳过后续训练，便于保存模型；

train_fuxi_short.py、train_fuxi_medium.py、train_fuxi_long.py同理在相应位置加入2个break以及exit()，具体行号可能有所差异，但上下文基本一致，下述为相关代码段及前后文。

```
  ...
  ...
fuxi_model.train()
train_loss = 0
batch_start_time = time.time()
for j, data in enumerate(train_dataloader):
    if j == 10: # 新增代码便于快速测试
      	break
    invar = data[0].to(local_rank, dtype=torch.float32) # B, T, C, H, W
    invar = invar.permute(0, 2, 1, 3, 4) # B, C, T, H, W
  ...
  ...
with torch.no_grad():
  for j, data in enumerate(val_dataloader):
      if j == 10: # 新增代码便于快速测试
          break
      invar = data[0].to(local_rank, dtype=torch.float32) # B, T, C, H, W
      invar = invar.permute(0, 2, 1, 3, 4) # B, C, T, H, W
  ...
  ...
if valid_loss < best_valid_loss:
  best_valid_loss = valid_loss
  best_loss_epoch = epoch
  world_rank == 0 and save_checkpoint(
      fuxi_model,
      optimizer,
      scheduler,
      best_valid_loss,
      best_loss_epoch,
      cfg.checkpoint_dir,
  )
  is_save_ckp = True
  exit()# 新增代码便于快速测试
```

在inference_fuxi_short.py、inference_fuxi_medium.py、inference_fuxi_long.py的25行附近加入break，快速跳过重复迭代预测的过程，加速推理

```
  ...
  ...
invar = invar.permute(0, 2, 1, 3, 4) # B, C, T, H, W
outvar = data[1].to('cuda:0', dtype=torch.float32)
for t in range(step):
    if t > 1:# 新增代码便于快速测试
        break
    outvar_pred = model(invar)
    invar[:, :, 0] = invar[:, :, -1]
    invar[:, :, -1] = outvar_pred
  ...
  ...
>>>>>>> new_manual-biao
```

##### 许可证

<<<<<<< HEAD
Pangu_weather项目（包括代码和模型参数）在[Apache 2.0](https://github.com/bytedance/Protenix/blob/main/LICENSE)许可下提供，可免费用于学术研究和商业用途。
=======
Fu xi项目（包括代码和模型参数）在[Apache 2.0](https://github.com/bytedance/Protenix/blob/main/LICENSE)许可下提供，可免费用于学术研究和商业用途。
>>>>>>> new_manual-biao



## 生命科学 （AI for Life）

#### Protenix

##### 模型简介

Protenix是字节跳动AML AI4Science团队开发的一款基于PyTorch框架的生物分子结构预测模型。作为AF3的可训练复现且完全开源的项目，Protenix成功打破了AlphaFold3在实际应用领域的局限性。研究人员不仅可以使用该模型生成新的预测结果，还能针对特定应用场景对模型进行微调。Protenix在不同分子类型的结构预测中表现出色，其预测效果与AlphaFold3、AlphaFold-Multimer 2.3和RoseTTAFold2NA相比具有竞争力。

##### 模型结构

主要参考AlphaFold3网络结构： 

![](./image/alphafold3-architecture.png)

##### 数据集准备

<<<<<<< HEAD
训练及推理数据集已存放在**`**/public/SothisAI/sharingCenter/data/easyscience/protenix**`**目录，当前环境可访问。  

该数据集大小约 1T，数据集目录结构如下，数据集路径由**`**./configs/configs_data.py**`**文件中**`** DATA_ROOT_DIR**`** 指定。
=======
该数据集大小约 1T，数据集目录结构如下。
>>>>>>> new_manual-biao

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

<<<<<<< HEAD
微调数据集示例列表可查看文件 *./ft_datasets/finetune_subset.txt*。  

推理需要输入json文件可参考文件 *./infer_datasets/example.json*。
=======
微调数据集示例列表可查看文件 *onescience/examples/biosciences/protenix/ft_datasets/finetune_subset.txt*。  

推理需要输入json文件可参考文件 *onescience/examples/biosciences/protenix/infer_datasets/example.json*。
>>>>>>> new_manual-biao

##### 训练

**单卡训练**

<<<<<<< HEAD
运行`./runner/train.py`脚本进行微调训练，暂不支持`USE_DEEPSPEED_EVO_ATTTENTION`和`fast_layernorm`功能，默认不开启。<br>
微调过程大多参数与训练脚本中设置类似，下面仅介绍不同于训练过程的参数设置：

- checkpoint_path：预训练权重文件路径
- run_name：模型名称，微调阶段名称为`protenix_finetune`
- load_checkpoint_path：预训练权重文件路径
- load_ema_checkpoint_path：设置同`load_checkpoint_path`
- data.weightedPDB_before2109_wopb_nometalc_0925.base_info.pdb_list：微调示例数据集列表

```shell
=======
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

>>>>>>> new_manual-biao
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
<<<<<<< HEAD
--load_checkpoint_path $checkpoint_path \
--load_ema_checkpoint_path $checkpoint_path \
--data.train_sets weightedPDB_before2109_wopb_nometalc_0925 \
--data.weightedPDB_before2109_wopb_nometalc_0925.base_info.pdb_list ft_datasets/finetune_subset.txt \
--data.test_sets recentPDB_1536_sample384_0925,posebusters_0925
```

**单节点多卡微调**

```shell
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
    --load_checkpoint_path $checkpoint_path \
    --load_ema_checkpoint_path $checkpoint_path \
    --data.train_sets weightedPDB_before2109_wopb_nometalc_0925 \
    --data.weightedPDB_before2109_wopb_nometalc_0925.base_info.pdb_list ft_datasets/finetune_subset.txt \
    --data.test_sets recentPDB_1536_sample384_0925,posebusters_0925
=======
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

>>>>>>> new_manual-biao
```

**多节点训练**

slurm提交

```shell
sbatch  slurm脚本
```





##### 推理

<<<<<<< HEAD
运行`./runner/inference.py`脚本进行推理，暂不支持`USE_DEEPSPEED_EVO_ATTTENTION`和`fast_layernorm`功能，默认不开启。<br>
主要参数介绍：

- seeds：随机种子确保结果可复现，默认101
=======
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
>>>>>>> new_manual-biao
- input_json_path：输入json文件路径
- dtype：推理精度，`bf16`和`fp32`可选
- num_workers：默认16，可根据测试环境cpu资源进行增减
- dump_dir：推理结果保存路径
- model.N_cycle：推理循环次数，默认10
- sample_diffusion.N_sample：推理生成样本个数，默认5
<<<<<<< HEAD
- sample_diffusion.N_step: diffusion过程的步骤数，默认200
- load_checkpoint_path: 设置进行推理的预训练模型路径



```shell
# 待补全
python3 runner/inference.py \
--seeds $seed \
--dtype bf16 \
--num_workers 8 \
--load_checkpoint_path $load_checkpoint_path \
--dump_dir $dump_dir \
--input_json_path $input_json_path \
--model.N_cycle $N_cycle \
--sample_diffusion.N_sample $N_sample \
--sample_diffusion.N_step $N_step
```

##### 在超算互联网使用

=======
- sample_diffusion.N_step: 评估过程中，扩散过程的步骤数减少到`sample_diffusion.N_step`个以提高效率，默认200
- checkpoint_path: 设置进行微调的预训练模型路径

##### 在超算互联网使用
商品地址：[Protenix训练推理](https://www.scnet.cn/ui/mall/detail/goods?type=software&common1=MODEL&shopId=1846026866430099458&id=1870497197062049794&resource=MODEL&keyword=Protenix%E8%AE%AD%E7%BB%83%E6%8E%A8%E7%90%86)
>>>>>>> new_manual-biao


##### 许可证

Protenix 项目（包括代码和模型参数）在[Apache 2.0](https://github.com/bytedance/Protenix/blob/main/LICENSE)许可下提供，可免费用于学术研究和商业用途。



<<<<<<< HEAD


#### EVO2



=======
#### EVO2

##### 模型简介

Evo2 是一款面向基因组的基础模型，基于 **StripedHyena 2** 架构，支持**最长百万碱基上下文**，在大规模基因组数据集 **OpenGenome2** 上训练，覆盖细菌、古菌和真核等多类物种。模型提供 **7B** 和 **40B** 等版本，具备强大的长序列建模能力，可应用于变异效应预测、基因组设计和跨尺度序列分析。Evo2 已集成至本项目，支持高性能推理和微调，适合科研与实际生物学应用场景。

##### 模型结构
![](./image/evo2.jpg)

##### 环境安装
```shell
conda create -n your-name python=3.11 -y
pip install packages of constraints.txt
pip install -c constraints.txt .[bio]
```

##### 数据集准备
OpenGenome2 官方提供了两种格式的数据，该数据集大小约 2.5T，OpenGenome2[数据下载地址](https://modelscope.cn/datasets/arcinstitute/opengenome2)：

###### 1. 原始 FASTA 文件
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
###### 2. 预处理好的 JSON 文件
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

##### 模型转换

- 将单个 PyTorch 或 ZeRO-1 的 checkpoint（.pt 文件）转换为 NeMo2 格式
- 模型转化的脚本位置
  `onescience/examples/biosciences/evo2/tools/checkpoint_convert/convert_to_nemo.py`
- 实用示例
  `python tools/checkpoint_convert/convert_to_nemo.py --model-path <CKPT_FILE> --output-dir <OUTPUT_DIR>  --model-size <MODEL_SIZE>`

##### 7B 脚本示例
```bash
srun python tools/checkpoint_convert/convert_to_nemo.py \
  --model-path checkpoint/evo2_savanna_7b/savanna_evo2_7b.pt \
  --output-dir /work/share/ac8hkycjba/osmodels/evo2/nemo_model/nemo_evo2_7b \
  --model-size 7b_arc_longcontext 
```

##### 注意事项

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


 ##### 训练
`onescience/examples/biosciences/evo2/checkpoint` 和 `onescience/examples/biosciences/evo2/data`分别用于存放模型与数据，可以通过软链接的方式将目标路径指向这里。

**单节点多卡训练**

1. 需要加载dtk相关环境(以612为例)：
    ```bash
    source ~/dtk/dtk-25.04.1/env.sh
    source ~/dtk/dtk-25.04.1/cuda/env.sh
    module load compiler/gcc/12.2.0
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

# 612集群激活相关环境，508有所不同
source ~/dtk/dtk-25.04.1/env.sh
source ~/dtk/dtk-25.04.1/cuda/env.sh
module load compilers/gcc/12.2.0
source ~/conda.env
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

 ##### 推理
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

##### 在超算互联网使用

##### 许可证

evo2项目（包括代码和模型参数）在[Apache 2.0](https://github.com/ArcInstitute/evo2/LICENSE)许可下提供，可免费用于学术研究和商业用途。
>>>>>>> new_manual-biao


## 工业仿真

### 流体力学（AI for CFD）

<<<<<<< HEAD
=======
#### CFD_Benchmark 

##### 模型简介 

CFD_Benchmark 是一个面向深度学习研究者的开源库，特别适用于神经偏微分方程（PDE）求解器。该库基于清华大学开源的 GitHub 项目 [Neural-Solver-Library](https://github.com/thuml/Neural-Solver-Library/) 进行了扩展，支持DDP并行，加入了新的模型和数据集。

本库目前支持以下基准测试,且未来：

- 来自 [[FNO]](https://arxiv.org/abs/2010.08895) 和 [[geo-FNO]](https://arxiv.org/abs/2207.05209) 的六个标准基准
- PDEBench [[NeurIPS 2022 Track 数据集与基准]](https://arxiv.org/abs/2210.07182)，用于自回归任务的基准测试
- ShapeNet-Car 数据集 [[TOG 2018]](https://dl.acm.org/doi/abs/10.1145/3197517.3201325)，用于工业设计任务的基准测试
- BubbleML 数据集[[Multiphase Multiphysics Dataset]](https://arxiv.org/abs/2307.14623),用于研究多物理相变现象


##### 模型结构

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

##### 数据集准备

请参考对应基准测试下的数据集下载链接，下载所需数据集。

##### 训练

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

##### 许可证 

CFD_Benchmark 项目（包括代码和模型参数）在[Apache 2.0](https://github.com/bytedance/Protenix/blob/main/LICENSE)许可下提供，可免费用于学术研究和商业用途。

>>>>>>> new_manual-biao
#### DeepCFD 

##### 模型简介 

通过数值求解纳维-斯托克斯方程的计算流体动力学（CFD）仿真，在工程应用领域中是一个必不可少的工具。然而，对于实际流体问题，例如在气动外形优化中，CFD程序所需的计算成本和内存需求会变得非常高。这一高昂的成本与流体流动控制方程的复杂性相关联，其中包括难以解决的非线性偏微分项，这导致了长时间的计算，限制了设计方案迭代速度。

该模型参照 [DeepCFD](https://arxiv.org/abs/2004.08826) 的代码构建，基于卷积神经网络（CNN）模型，它能有效地为非均匀稳定层流的问题提供近似解。它能够直接从用最先进CFD代码生成的真实数据中学习纳维-斯托克斯方程的完整解，包括速度场和压力场。使用DeepCFD，在低误差率的情况下，相比传统CFD方法，速度提高了最多三个数量级。


##### 模型结构

该项目中包括单解码器和多解码器的 “AutoEncoder” 及 “UNet” 架构，具体细节可参考[原论文](https://arxiv.org/abs/2004.08826)。

##### 数据集准备

此项目的数据集可以使用以此链接[下载](https://zenodo.org/record/3666056/files/DeepCFD.zip?download=1)。该文件夹包含文件 dataX 和 dataY，其中第一个文件提供了981个管道流样本的几何输入信息，而dataY文件则提供了这些样本的真实CFD解，包括使用simpleFOAM求解器得到的速度（Ux和Uy）场和压力（p）场。图1详细描述了每个文件的结构。

该数据集中的数据使用 OpenFOAM 求得。数据集有两个文件 dataX 和 dataY。dataX 包含 981 个通道流样本几何形状的输入信息，dataY 包含对应的 OpenFOAM 求解结果。dataX 和 dataY 都具有相同的维度（Ns，Nc，Nx，Ny），其中第一轴是样本数（Ns），第二轴是通道数（Nc），第三和第四轴分别是 x 和 y 中的元素数量（Nx 和 Ny）。在输入数据 dataX 中，第一通道是计算域中障碍物的SDF（Signed distance function），第二通道是流动区域的标签，第三通道是计算域边界的 SDF。在输出数据 dataY 中，第一个通道是水平速度分量（Ux），第二个通道是垂直速度分量（Uy），第三个通道是流体压强（p）。
<p align="center">
<img src="./image/DeepCFD_DataStruct.png" height = "400" alt="" align=center />
<br><br>
<b></b> DeepCFD 数据集结构
</p>

用户也可以添加自己的数据集用于训练和推理。

##### 训练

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


##### 超算互联网使用

商品地址：[商品详情](https://www.scnet.cn/ui/mall/detail/goods?type=software&common1=MODEL&id=1869646180991709186&resource=MODEL&keyword=deepcfd)

##### 许可证 

DeepCFD 项目（包括代码和模型参数）在[Apache 2.0](https://github.com/bytedance/Protenix/blob/main/LICENSE)许可下提供，可免费用于学术研究和商业用途。



#### Vortex_shedding_MGN

##### 模型简介 

该示例是 [DeepMind](https://github.com/deepmind/deepmind-research/tree/master/meshgraphnets) 涡街示例的 PyTorch 版本重实现。演示了如何训练图神经网络（GNN）以评估参数化几何上的瞬态涡街。

MeshGraphNets 是一种用于处理网格数据的图神经网络（GNN）架构，特别适用于模拟物理系统中的复杂相互作用。MeshGraphNets 结合了图神经网络的强大表示能力和物理模拟的精确性，能够高效地模拟和预测复杂的物理现象。

##### 模型结构 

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

##### 数据集准备 

本示例使用涡街数据集。数据集包含 51 个训练样本和 50 个测试样本，这些样本均使用 OpenFOAM 在不规则的二维三角网格上模拟得到，每个样本包含 401 个时间步，时间步长为 0.5 秒。样本中的雷诺数各不相同。每个样本共享相同的网格，节点数为 1699。可以通过执行以下命令从DeepMind的仓库下载数据：

```shell
cd raw_dataset
sh download_dataset.sh cylinder_flow
```

##### 训练 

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


##### 超算互联网使用

商品地址：[商品详情](https://www.scnet.cn/ui/mall/detail/goods?type=software&common1=MODEL&id=1848650507239088129&resource=MODEL&keyword=meshgraphnet)

##### 许可证 

Vortex_shedding_MGN 项目（包括代码和模型参数）在[Apache 2.0](https://github.com/bytedance/Protenix/blob/main/LICENSE)许可下提供，可免费用于学术研究和商业用途。


#### Lagrangian_MGN
##### 模型简介 
这是一个基于粒子模拟的MeshGraphNet示例，基于[Learning to Simulate](https://sites.google.com/view/learning-to-simulate/)工作。它演示了如何使用图神经网络（GNN）模拟拉格朗日流体、固体和可变形材料。

在本项目中，我们提供了一个基于拉格朗日网格的流体仿真示例。拉格朗日网格采用基于粒子的方法，其中顶点代表流体粒子，边则表示它们之间的相互作用。与欧拉网格（网格固定不变）相比，拉格朗日网格更加灵活，因为它不需要对领域进行网格划分或与边界对齐。

因此，拉格朗日网格非常适合表示复杂的几何形状和自由边界问题，例如水花飞溅和物体碰撞。然而，拉格朗日仿真的一个缺点是通常需要设置更小的时间步长，以保持物理预测的有效性。


##### 模型结构 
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


##### 数据集准备 
对于这个例子，我们使用[DeepMind的粒子物理数据集](https://sites.google.com/view/learning-to-simulate).其中一些数据集包含基于粒子的流体飞溅和反弹模拟在盒子或立方体内，而其他人则使用沙子或粘稠物等材料。总共有17个数据集，其中一些如下：

| Datasets     | Num Particles | Num Time Steps |    dt    | Ground Truth Simulator |
|--------------|---------------|----------------|----------|------------------------|
| Water-3D     | 14k           | 800            | 5ms      | SPH                    |
| Water        | 2k            | 1000           | 2.5ms    | MPM                    |
| WaterRamp    | 2.5k          | 600            | 2.5ms    | MPM                    |
| Sand         | 2k            | 320            | 2.5ms    | MPM                    |
| Goop         | 1.9k          | 400            | 2.5ms    | MPM                    |

请参阅[原始论文]中的**B.1**节(https://arxiv.org/abs/2002.09405).

要从DeepMind的仓库下载数据，请运行：

```shell
cd raw_dataset
bash download_dataset.sh Water ./data/
```
其中，`Water`为数据集名称，  `./data/`为数据存储的目录
##### 训练 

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

##### 许可证 

Lagrangian_MGN 项目（包括代码和模型参数）在[Apache 2.0](https://github.com/bytedance/Protenix/blob/main/LICENSE)许可下提供，可免费用于学术研究和商业用途。

#### Transolver-Car-Design
##### 模型简介 
这是一个用于预测汽车设计任务的模型，它用于预测驾驶汽车周围的风速和表面压力，以此来计算风阻系数。模型参照[Transolver](https://arxiv.org/abs/2402.02366) 中的开源模型代码进行构建。

<p align="center">
<img src="./image/car_task.png" height = "250" alt="" align=center />
<br><br>
<b></b> 汽车设计任务
</p>

##### 模型结构 

Transolver是一种基于物理感知令牌的Transformer PDE求解器，通过将网格点自适应划分为物理相关的切片，实现令牌级别的物理注意力计算，显著降低计算复杂度并提升几何泛化能力。其核心特点包括线性复杂度的高效注意力机制、对非结构化网格的天然适应性，以及在复杂物理场景和分布外条件下的强泛化性能。

##### 数据集准备 

原始数据可以此处[[下载]](http://www.nobuyuki-umetani.com/publication/mlcfd_data.zip)，由[Nobuyuki Umetani](https://dl.acm.org/doi/abs/10.1145/3197517.3201325)提供。

##### 训练 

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

| 参数名             | 类型    | 默认值                         | 作用说明                                            |
|--------------------|---------|-------------------------------|---------------------------------------------------|
| `--data_dir`       | str     | `./dataset/mlcfd_data/training_data` | 训练数据所在目录路径，包含所有原始CFD数据文件。           |
| `--preprocessed_save_dir`       | str     | `./dataset/mlcfd_data/preprocessed_data` | 预处理数据保存目录，用于存储处理后的训练/验证数据。        |
| `--model_save_dir`       | str     | `./metrics` | 训练后的模型保存目录。        |
| `--fold_id`        | int     | 0                             | 选择哪个param子文件夹作为测试/验证集。|
| `--gpu`            | int     | 0                             | 指定使用的GPU编号，默认为0，若无GPU则使用CPU。           |
| `--val_iter`       | int     | 10                            | 验证时每隔多少个训练迭代执行一次模型验证。                |
| `--cfd_config_dir` | str     | `cfd/cfd_params.yaml`         | CFD仿真参数配置文件路径。                               |
| `--cfd_model`      | str     | `Transolver`                  | 选择的CFD模型名称。                                    |
| `--cfd_mesh`       | bool    | False                         | 是否使用CFD网格信息，启用后会使用网格相关特征。             |
| `--r`              | float   | 0.2                           | 影响图神经网络邻域范围的半径参数。                       |
| `--weight`         | float   | 0.5                           | 压力项损失的权重比例，默认0.5。                         |
| `--lr`             | float   | 0.001                         | 模型训练时初始的学习率。                                   |
| `--batch_size`     | int     | 1                             | 训练或验证时的批大小。                                 |
| `--nb_epochs`      | int     | 200                           | 总训练轮数。                                          |
| `--preprocessed`   | int     | 1                             | 是否使用预处理数据，1为使用，0为不使用。                 |
| `--result_dir`  | str     | `./results`             | 推理结果保存的根目录，包括npy、vtk、vis等子目录。     |
| `--save_vtk`     | bool    | False                   | 是否保存推理预测结果为VTK文件，便于后续可视化。         |
| `--visualize`    | bool    | False                   | 是否基于VTK文件生成可视化图片，需配合`--save_vtk`使用。   |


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
##### 许可证 
Transolver-Car-Design 项目（包括代码和模型参数）在[Apache 2.0](https://github.com/bytedance/Protenix/blob/main/LICENSE)许可下提供，可免费用于学术研究和商业用途。


#### Transolver-Airfoil-Design
##### 模型简介 
这是一个用于翼型设计的模型，它用于在不同雷诺数和攻角条件下，估计二维翼型周围及表面的物理量。模型参照[Transolver](https://arxiv.org/abs/2402.02366) 中的开源模型代码进行构建。


<p align="center">
<img src="./image/airfoil_task.png" height = "220" alt="" align=center />
<br><br>
<b></b> 翼型设计任务
</p>

##### 模型结构 

Transolver是一种基于物理感知令牌的Transformer PDE求解器，通过将网格点自适应划分为物理相关的切片，实现令牌级别的物理注意力计算，显著降低计算复杂度并提升几何泛化能力。其核心特点包括线性复杂度的高效注意力机制、对非结构化网格的天然适应性，以及在复杂物理场景和分布外条件下的强泛化性能。

##### 数据集准备 

实验数据由[AirfRANS](https://github.com/Extrality/AirfRANS)提供。您可以通过此[链接](https://data.isir.upmc.fr/extrality/NeurIPS_2022/Dataset.zip)直接下载（9.3GB），可以通过此通过此[链接](https://airfrans.readthedocs.io/en/latest/notes/introduction.html)查看数据集的一些描述。

##### 训练 
1. 需要额外安装torch_cluster依赖包，请执行以下命令：
```
pip install http://112.11.119.99:18000/debug/fastpt/das1.5/torch_cluster-1.6.3-cp310-cp310-manylinux_2_28_x86_64.whl
pip install seaborn
```
2. 训练

参数说明

| 参数名              | 类型    | 默认值              | 作用说明                                                                                      |
|---------------------|---------|--------------------|---------------------------------------------------------------------------------------------|
| `--data_path`        | str     | `./dataset/Dataset`| 数据集路径。注意不要在路径末尾添加多余空格。                                                   |
| `--save_path`        | str     | `./metrics`        | 模型及相关指标的保存路径。                                                                     |
| `--result_path`      | str     | `./results`        | 预测结果保存路径。                                                                             |
| `--model`            | str     | `Transolver`       | 选择训练的模型，可选项包括 Transolver, MLP, GraphSAGE, PointNet, GUNet。默认 Transolver。       |
| `-n, --nmodel`       | int     | 1                  | 训练模型的数量，用于标准差估计。默认值为1。                                                    |
| `-w, --weight`       | float   | 1                  | 表面损失项前的权重。默认值为1。                                                                |
| `-t, --task`         | str     | `full`             | 训练任务类型，可选 "full"、"scarce"、"reynolds"、"aoa"。默认 "full"。                         |
| `-s, --score`        | int     | 0                  | 是否在训练模型后直接进行推理评估，0表示不计算，非0表示计算。默认0。                             |
| `--gpu`              | int     | 0                  | 指定使用的GPU编号，默认为0，如无GPU则使用CPU。                                                |
| `-n_test`            | int     | 3                  | 进行推理的翼型数量，将从给定数据集中随机抽取。默认3个。                                         |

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

##### 许可证 
Transolver-Airfoil-Design 项目（包括代码和模型参数）在[Apache 2.0](https://github.com/bytedance/Protenix/blob/main/LICENSE)许可下提供，可免费用于学术研究和商业用途。

<<<<<<< HEAD
=======
#### EagleMeshTransformer

##### 模型简介 

传统上，流体动力学的估计通过解纳维-斯托克斯方程的数值模拟和积分实现，这在高端硬件上依然计算复杂且耗时极大。该问题极具挑战，近期通过机器学习，尤其是图神经网络(GNN)及其变体，在静态场景中固定几何体数据集上进行了训练和评估。我们试图突破现有方法的复杂度限制，提出了一个新的模型、方法和基准。本项目介绍了Eagle数据集，一个包含约110万个二维网格的大规模数据集，数据来源于由移动流源与非线性场景结构相互作用产生的非稳态流体动力学模拟。数据涵盖600个不同的三种类型场景。为在这个具有挑战性的数据集上预测压力和速度，我们设计了一个新的网格变换器，结合了节点聚类、图池化和全局注意力机制，以在一次迭代中学习跨空间距离较远点之间的长距离依赖，而非传统GNN需要多次迭代。实验显示该方法在合成和真实数据集及EAGLE上均优于现有最先进方法。

##### 模型结构 

MeshTransformer是一种基于网格变换器的神经网络架构，专门用于复杂湍流流体动力学的预测。其核心特点在于通过节点聚类和图池化将高分辨率非均匀网格压缩为粗粒度表示，从而在降低计算复杂度的同时，保留关键空间结构信息；随后在聚类中心上应用多头自注意力机制，实现单步内全局依赖建模，有效捕捉气流中的长程相互作用。解码器通过图神经网络将粗粒度特征上采样至原始网格，实现速度和压力场的自回归预测。该模型在多个流体数据集上优于现有方法，尤其擅长处理动态、非定常湍流，且注意力机制可自适应气流结构，体现出较强的物理可解释性。

<p align="center">
<img src="./image/Eagle.png" height = "220" alt="" align=center />
<br><br>
<b></b>MeshTransformer 模型架构 
</p>

##### 数据集准备 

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

##### 训练 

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

##### 许可证 

EagleMeshTransformer 项目（包括代码和模型参数）在[Apache 2.0](https://github.com/bytedance/Protenix/blob/main/LICENSE)许可下提供，可免费用于学术研究和商业用途。

>>>>>>> new_manual-biao
#### CFDbench

##### 模型简介 


CFDBench 是一个用于评估在具有各种边界条件、物理特性和域几何形状的流体动力学中机器学习方法的大规模基准。它由计算流体动力学（CFD）中的四个经典问题组成，具有许多不同的操作参数，使其非常适合测试替代模型的推理时间泛化能力。这种泛化能力对于在将替代模型应用于新问题时避免昂贵的重新训练至关重要。模型参照[CFDBench ](https://arxiv.org/abs/2310.05963) 中的开源模型代码进行构建。

<p align="center">
<img src="./image/flow-examples.png" height = "140" alt="" align=center />
<br><br>
<b></b> 
</p>

##### 模型结构 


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

##### 数据集准备 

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

##### 训练 

**单卡训练**

运行`train.py`或`train_auto.py`分别训练非自回归或自回归模型。使用`--model`指定模型，它必须是以下之一：

Model | Value for `--model` | Script
--- | --- | ---
Non-autoregrssive FFN | `ffn` | `train.py`
Non-autoregressive DeepONet | `deeponet` | `train.py`
Autoregressive Auto-FFN | `auto_ffn` | `train_auto.py`
Autoregressive Auto-DeepONet | `auto_deeponet` | `train_auto.py`
Autoregressive Auto-EDeepONet | `auto_edeeponet` | `train_auto.py`
Autoregressive Auto-DeepONetCNN | `auto_deeponet_cnn` | `train_auto.py`
Autoregressive ResNet | `resnet` | `train_auto.py`
Autoregressive U-Net | `unet` | `train_auto.py`
Autoregressive FNO | `fno` | `train_auto.py`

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

##### 超算互联网使用

商品地址：[商品详情](https://www.scnet.cn/ui/mall/detail/goods?type=software&common1=MODEL&shopId=1846026866430099458&id=1879791455967301633&resource=MODEL&keyword=cfdbench)

##### 许可证 

CFDbench 项目（包括代码和模型参数）在[Apache 2.0](https://github.com/bytedance/Protenix/blob/main/LICENSE)许可下提供，可免费用于学术研究和商业用途。

#### BENO

##### 模型简介 

<<<<<<< HEAD
##### 模型结构 

##### 数据集准备 

##### 训练 

##### 许可证 

=======
边界嵌入神经算子（BENO）是一个新型的算子网络，该算子将复杂边界形状和非均匀边界值合并到椭圆偏微分方程的求解中。

##### 模型结构 

BENO模型架构如下所示：

<p align="center">
<img src="./image/beno_arch.png" height = "220" alt="" align=center />
<br><br>
<b></b>BENO模型架构 
</p>

##### 数据集准备 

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

##### 训练 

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

##### 许可证 

BENO 项目（包括代码和模型参数）在[Apache 2.0](https://github.com/bytedance/Protenix/blob/main/LICENSE)许可下提供，可免费用于学术研究和商业用途。

>>>>>>> new_manual-biao
#### PDENNEval

##### 模型简介 

这是一个求解PDE的模型集，包括8个微分方程的神经网络模型。模型参照[PDENNEval](https://www.ijcai.org/proceedings/2024/573) 中的开源模型代码进行构建。

##### 模型结构 

PDENNEval 对 8 种用于偏微分方程（PDE）的神经网络（NN）方法进行了全面和系统的评估，其中包括 2 种基于函数学习的神经网络方法： [PINN](https://www.sciencedirect.com/science/article/abs/pii/S0021999118307125), [WAN](https://arxiv.org/abs/1907.08272) 以及 6 种基于算子学习的神经网络方法： [U-Net](https://arxiv.org/abs/1505.04597), [MPNN](https://arxiv.org/abs/2202.03376), [FNO](https://arxiv.org/abs/2010.08895), [DeepONet](https://arxiv.org/abs/1910.03193), [PINO](https://arxiv.org/abs/2111.03794), [U-NO](https://arxiv.org/abs/2204.11127). 在这个代码库中，我们提供了所有评估方法的代码参考。

##### 数据集准备 

我们评估中使用的数据来自两个来源： [PDEBench](https://arxiv.org/abs/2210.07182) 和自生成的数据。

PDEBench 提供了涵盖广泛偏微分方程（PDE）的大规模数据集。可以从 [DaRUS 数据库](https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi:10.18419/darus-2986) 下载这些数据集。我们工作中使用的数据文件如下：

| PDE | 文件名 | 文件大小 | 
| :--- | :---: | :---: |
| 1D Advection | 1D_Advection_Sols_beta0.1.hdf5 | 7.7G |
| 1D Diffusion-Reaction | ReacDiff_Nu0.5_Rho1.0.hdf5 | 3.9G | 
| 1D Burgers| 1D_Burgers_Sols_Nu0.001.hdf5 | 7.7G |
| 1D Diffusion-Sorption | 1D_diff-sorp_NA_NA.h5 | 4.0G |
| 1D Compressible NS | 1D_CFD_Rand_Eta0.1_Zeta0.1_periodic_Train.hdf5 | 12G | 
| 2D Compressible NS | 2D_CFD_Rand_M0.1_Eta0.1_Zeta0.1_periodic_128_Train.hdf5 | 52G | 
| 2D Darcy Flow | 2D_DarcyFlow_beta1.0_Train.hdf5 | 1.3G |
| 2D Shallow Water | 2D_rdb_NA_NA.h5 | 6.2G |
| 3D Compressible NS | 3D_CFD_Rand_M1.0_Eta1e-08_Zeta1e-08 _periodic_Train.hdf5 | 83G |

自生成数据

| PDE | 文件大小 | 下载链接 | 
| :--- | :--- | :---: |
| 1D Allen-Cahn 方程 | 3.9G | [链接](http://aisccc.cn/database/data-details?id=52&type=resource) |
| 1D Cahn-Hilliard 方程 | 3.9G | [链接](http://aisccc.cn/database/data-details?id=48&type=resource) | 
| 2D Allen-Cahn 方程 | 6.2G | [链接](http://aisccc.cn/database/data-details?id=56&type=resource) |
| 2D Black-Scholes-Barenblatt 方程 | 6.2G | [链接](http://aisccc.cn/database/data-details?id=53&type=resource) |
| 3D Euler 方程 | 83G | [链接](http://aisccc.cn/database/data-details?id=54&type=resource) | 
| 3D Maxwell 方程 | 5.9G | [链接](http://aisccc.cn/database/data-details?id=55&type=resource) |

##### 训练 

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

##### 超算互联网使用

商品地址：[商品详情](https://www.scnet.cn/ui/mall/detail/goods?type=software&shopId=1846026866430099458&common1=MODEL&id=1871162040368062465&resource=MODEL)

##### 许可证 

PDENNEval 项目（包括代码和模型参数）在[Apache 2.0](https://github.com/bytedance/Protenix/blob/main/LICENSE)许可下提供，可免费用于学术研究和商业用途

#### Pinnsformer

##### 模型简介 

物理信息神经网络（PINNs）作为一种有潜力的深度学习框架，已崭露头角，用于近似求解偏微分方程（PDEs）的数值解。然而，传统的基于多层感知（MLP）的PINNs忽视了实际物理系统中固有的重要时间依赖性，因此无法全局传播初始条件约束，并在不同场景下准确捕捉真实解。PINNsFormer通过利用多头注意力机制来捕捉时间依赖性，从而能够更准确地近似PDE解。PINNsFormer将点式输入转换为伪序列，并用序列损失取代点式PINNs损失。模型参照[PDENNEval](https://arxiv.org/abs/2307.11833) 中的开源模型代码进行构建。

##### 模型结构 

项目中涉及到了多个模型的对比，下面是代码中提到的各个关键词的具体描述和参考文献：

PINNsFormer：[PINNsFormer]((https://arxiv.org/abs/2307.11833))结合了Transformer的注意力机制优势和专门设计的时空嵌入方法，实现了在物理信息神经网络中的高效且准确的时空依赖建模。

PINN：[经典的PINN](https://arxiv.org/abs/1711.10561)方法通过将物理方程作为损失函数直接融入神经网络训练，实现了数据驱动与物理约束的结合，但通常依赖简单的前馈网络结构，难以高效捕捉复杂的时空依赖关系。

QRes：[QRes（quadratic residual networks）](https://doi.org/10.1137/1.9781611976700.76)模型通过在每层神经元中引入二次残差非线性，有效提升了网络的表达能力和参数效率，实现了较普通深度神经网络更快的收敛速度和更优的偏微分方程正逆问题求解性能。

FLS：[FLS（First-Layer Sine）](https://doi.org/10.1109/TAI.2022.3192362)通过在PINN中对输入进行正弦映射，显著增强了输入梯度的多样性，有效避免PINN训练中常见的局部极小值困境，实现了对高频物理模式的更好拟合和更稳定的收敛。

NTK：[NTK（Neural Tangent Kernel）](https://doi.org/10.1016/j.jcp.2021.110768)方法通过分析PINNs在无限宽度极限下的训练动力学，揭示了不同损失项收敛速度差异，并提出基于NTK特征值的自适应梯度下降算法，有效提升了训练收敛的稳定性和效率。

##### 数据集准备 

我们有四种场景用于求解偏微分方程（PDEs），每个场景都包括四种不同的模型构建方法的比较。

我们为一维反应方程、一维波动方程、对流方程和纳维-斯托克斯方程提供了相应的`Notebook`。这些演示包含了训练、测试以及获取真实数据的所有代码。

在1d_reaction目录中，针对一维反应方程，我们提供了pinnsformer方法和其他三种方法的训练，测试和可视化结果做对比。

在1d_wave目录中，针对一维波动方程，我们提供了pinnsformer方法和其他三种方法的训练，测试和可视化结果做对比。

在convection目录中，针对对流方程，我们提供了pinnsformer方法和其他三种方法的训练，测试和可视化结果做对比。

在navier_stokes目录中，针对纳维-斯托克斯方程，我们提供了pinnsformer方法和其他三种方法的训练，测试和可视化结果做对比。

下面是对流方程和纳维-斯托克斯方程所需要数据集，用于读取初始状态和作为真实值对比：

[Baidu Drive (百度网盘)](https://pan.baidu.com/s/1pM4ICc6FJX5pLF7WEoozxQ?pwd=5gha) (提取码: 5gha)

下载完数据放入对应的文件夹即可。

##### 训练 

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

##### 超算互联网使用

商品地址：[商品详情]([商品详情](https://www.scnet.cn/ui/mall/detail/goods?type=software&shopId=1846026866430099458&common1=MODEL&id=1870355331497668610&resource=MODEL))

##### 许可证 

PDENNEval 项目（包括代码和模型参数）在[Apache 2.0](https://github.com/bytedance/Protenix/blob/main/LICENSE)许可下提供，可免费用于学术研究和商业用途

### 固体力学（AI for Solid）

#### Plane_stress 

##### 模型简介 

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


##### 模型结构

本项目中的物理信息神经网络（PINN）采用多层全连接神经网络（Fully Connected Neural Network, FCNN）作为基础结构。网络输入为空间坐标，输出为目标物理场变量（如应力和位移）。网络通过自动微分技术嵌入物理方程约束，使得模型在满足数据拟合的同时严格遵守对应的偏微分方程（PDE）。


##### 数据集准备

物理驱动的 PINN（Physics-Informed Neural Network）无需传统的训练数据，仅依赖于空间域中的采样点。在本项目中，采样点通过在空间域内随机生成的方式构建，为模型提供计算与约束所需的网格节点。

##### 训练

**单卡训练**

```shell
python Train.py 
```

推理

```shell
python Inference.py 
```



## 材料化学（AI for Chemistry)

<<<<<<< HEAD


#### MACE





=======
#### MACE

##### 模型简介

MACE是一种基于图神经网络（GNN）技术的深度学习模型，主要用于材料科学和化学领域的原子级性质预测。该模型通过图卷积网络（GNN）来建模分子和晶体中的原子之间的相互作用，利用原子级别的信息进行训练，能够精准预测材料的能量、力、应力等物理量。MACE模型通过处理原子间的局部和全局特征，提供了强大的表达能力，适应性强，广泛应用于分子动力学模拟和材料设计等任务。

##### 模型结构 

MACE采用图神经网络（GNN）作为基础架构，通过以下几个关键步骤进行建模：

1. **输入阶段**：模型接收原子图数据作为输入，每个原子节点表示一个原子，边表示化学键。每个节点包含原子的类型、电子结构等信息。
2. **图卷积阶段**：通过图卷积层，MACE能够从邻居原子节点中聚合信息，捕捉原子之间的相互作用关系。通过多层图卷积，模型提取局部和全局特征，学习原子间的复杂关系。
3. **全局特征聚合**：除了局部的原子交互信息外，MACE还通过全局特征聚合来整合分子或晶体的整体结构特征，进一步提高了对长程相互作用的建模能力。
4. **输出阶段**：经过多层图卷积和全局信息聚合后，MACE通过全连接层输出预测值，例如材料的能量、力、应力等物理量。

这一结构使得MACE能够在分子和材料科学领域有效应用，帮助实现更精确的预测和模拟

##### 数据集准备

测试训练数据集可以从/work/share/ac8hkycjba/osdatasets/MACE下载。

用户可自备数据集进行训练

MACE模型相关文件夹解释（若没有相关文件夹需要自行建立)

- data：下载的数据集文件夹

- checkpoints ：中间快照（epoch 粒度，方便恢复训练）。

- MACE_models ： 最终模型 & 评估结果（成品模型、编译版、评估 extxyz）。也可存放预训练模型可以 从/work/share/ac8hkycjba/osmodels/mace 下载。

- results ：训练日志 & 指标记录（loss、mae、rmse、绘图）。

- logs:  存放训练日志等信息。

- scripts： 存放脚本：转换为支持lammps的模型


#####   训练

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

##### 评估和推理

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

##### 许可证

MACE项目包括（代码和模型参数）在[Apache 2.0](https://github.com/bytedance/Protenix/blob/main/LICENSE)许可下提供，可免费用于学术研究和商业用途。

#### UMA

##### 模型简介

UMA 模型是 Meta FAIR 团队提出的一类原子级通用基础模型，旨在提升化学与材料科学（如药物发现、储能与半导体制造）的计算效率和预测精度。该模型在超过 50 亿个独特的 3D 原子结构数据上进行训练，是迄今为止规模最大的原子级建模工作。研究表明，即便在无需微调的情况下，UMA 也能够在分子、材料和催化剂等多种任务中达到甚至超越专用模型的精度。UMA 结合了高效推理与大规模模型容量，为构建跨任务、跨领域的通用 AI 科学模型奠定了基础。

##### 模型架构

UMA 的核心创新在于引入了 **线性专家混合（MoLE）架构**。在推理过程中，路由器会根据任务类型和输入结构，仅激活少量专家网络（约 5000 万参数），从而在保持高速推理的同时支持总规模超过十亿参数的模型。模型输入包括任务类别（如 OMol、OC20、OMat、ODAC 等）、原子三维结构、系统电荷和自旋多重度等，经过任务嵌入与结构嵌入后，信息被送入 MoLE 专家网络进行学习与预测，最终输出能量（Energy）、力（Forces）和应力（Stress）等物理量。通过多任务学习与专家路由机制，UMA 实现了高效、灵活且具备强泛化能力的跨任务建模。

##### 模型训练的数据集

UMA 模型在 5 个具有不同理论水平的不同 DFT 数据集（omol,oc20.omat24.omc25,odac）上进行训练。UMA 任务是指与该 DFT 数据集关联的特定理论级别。UMA 学习给定任务的嵌入。因此，在推理时，用户必须指定他们想要使用 5 个嵌入中的哪一个来生成具有他们想要的 DFT 理论级别的输出。

- oc20 ：https://fair-chem.github.io/catalysts/datasets/oc20.html
- Omat：https://fair-chem.github.io/inorganic_materials/datasets/omat24.html
- Omol:https://huggingface.co/facebook/OMol25
- OMC：https://huggingface.co/facebook/OMC25
- ODAC：https://huggingface.co/facebook/ODAC25

UMA模型相关文件夹解释（若没有相关文件夹需自行建立）

- checkpoint：存放预训练模型，可从官网下载，https://huggingface.co/facebook/UMA，也可以从/work/share/ac8hkycjba/osmodels/uma 下载

- configs：基础的配置yaml模板，这些文件会被其他脚本用到，会将其中的一些空着的内容进行填充。

- dataset：下载的数据集文件夹

- inference：推理的脚本

- log：微调产生的日志

- models:里面存放一些底层的基础权重文件和配置文件

- scripts：一些脚本用来处理数据集转换为uma模型支持的数据集同时生成微调所需的配置文件

- uma_fineune_runs：存放微调的产生的输出结果比如权重文件等。


#####   微调数据集准备:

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

注意：自行在配置文件中checkpoint_location:  目前默认设置./checkpoint/uma-s-1p1.pt，你可以设置为自己检查点的位置checkpoint_location: newmodels/uma-s-1p1.pt（写为你的）（你也可以在configs文件夹下修改用于填充的基础yaml模板中的checkpoint_location:，将这里设置为你需要微调的模型路径，以后生成的配置文件都将以此进行微调）

##### 微调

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

##### 推理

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

##### 许可证

UMA项目包括（代码和模型参数）在[Apache 2.0](https://github.com/bytedance/Protenix/blob/main/LICENSE)许可下提供，可免费用于学术研究和商业用途。
>>>>>>> new_manual-biao


# 多学科数据集支持

## 地球科学

#### ERA5_0.25度再分析数据集

##### 数据集使用

```

```



##### 在超算互联网使用

数据集商品地址： https://www.scnet.cn/ui/mall/detail/goods?type=software&common1=DATA&id=1873234679967834114





## 生命信息

#### Alphafold3数据集

##### 数据集使用



##### 在超算互联网使用

数据集地址：

#### Protenix数据集

##### 在超算互联网使用

数据集地址：



#### Genecorpus-30M数据集





## 流体仿真





## 材料化学







# 实用模型结构

### Graph





# Baseline

## 地球科学

## 生命科学

## 流体仿真

## 材料化学



# 模型效果优化

## 强化学习



## MOE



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

### DualpipeV加速技术(赵中宁)



### 高性能核函数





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



### 显存预警工具



### 模型精度检查工具



# Science工作流



## 地球科学



## 生命信息



## 流体仿真



## 材料科学



# OneScience智能化



### 智能体介绍





### 基座模型部署

Onescience智能体目前使用了两个基座模型，Qwen2.5-7B-instuct和Qwen3-32B-dense模型。7B的模型可以在单节点单卡部署，32B的模型在单节点4卡k100AI服务器采用tensor并行部署。从测试效果上看，32B模型的推理效果更好，但速度稍慢一些。

另外Qwen3是混合推理模型，可以看到模型的推理和思考过程。

7B模型部署

```shell
conda activate vllm
source env_dtk25.04
python -m vllm.entrypoints.openai.api_server --model "/work/home/onescience2025/.cache/modelscope/hub/Qwen/Qwen2.5-7B-Instruct" --served-model-name "qwen7B"
```

32B模型部署

```shell
conda activate vllm
source env_dtk25.04
python -m vllm.entrypoints.openai.api_server --model "/work/home/onescience2025/deepseek/qwen3" --served-model-name "qwen3_32B" --tensor-parallel-size 4
```

<<<<<<< HEAD


=======
>>>>>>> new_manual-biao
### 功能介绍

#### 功能一：基于RAG的DCU科学应用计算平台使用助手

为了提升科研人员和工程技术人员在使用 DCU科学应用计算平台和Onescience框架过程中的效率和体验，我们构建了一个基于 RAG技术与本地知识库融合的智能助手系统。该助手能够精准理解用户提出的自然语言问题，并结合平台的实际使用文档、工程配置经验和科学计算软件知识，给出专业、上下文相关的解答与建议。

系统依托先进的 RAG 架构，将大语言模型的生成能力与本地化知识检索结合起来，解决了传统问答系统中“生成内容不可靠”与“无法结合私有知识”的痛点。我们通过构建结构化的知识库，涵盖了 DCU 平台的账户管理、作业调度、容器/虚拟环境配置、MPI 分布式计算、GPU 加速编程、常见科学软件使用（如 GROMACS、LAMMPS、Gaussian 等）、性能优化技巧、常见报错诊断等模块，实现了对用户多种使用场景的智能覆盖。

用户只需以自然语言提出问题，例如“如何提交一个使用8张GPU的深度学习作业？”或“为什么我的MPI作业中断在初始化阶段？”，系统就会基于上下文检索相关文档和历史经验，并结合语言模型生成高质量回答，做到“问一句，答到底”。此外，该系统支持多轮对话、代码/配置片段展示、超链接跳转等功能，增强实用性和交互性。

通过本助手系统，我们致力于降低平台使用门槛，减少人工支持负担，加速科研人员对高性能计算资源的掌握与利用，最终提升整个科研平台的服务智能化水平。

##### 使用案例1

**query：MACE单节点运行的命令是什么？**

> [ANSWER]
> <think>
> 好的，用户问的是MACE单节点运行的命令是什么。我需要先回想一下知识库里的相关内容。记得在“MACE适配与优化.docx”里有提到单节点运行的指令。让我查一下那个文件。
>
> 在文件里，有一个Python脚本示例，使用的是`mace_run_train`命令，后面跟着各种参数，比如模型名称、训练文件、设备设置为CUDA。另外还有一个使用`torchrun`的示例，里面包含了分布式训练的参数，但用户问的是单节点，可能不需要分布式设置。
>
> 需要注意的是，用户可能需要的是最基础的单节点运行命令，不需要多节点配置。所以应该选择不涉及分布式参数的那部分。比如直接运行`mace_run_train`并指定设备为CUDA，同时设置必要的训练参数。另外，文件里还提到了单节点运行的脚本示例，可能需要将路径和参数根据实际情况调整，比如训练数据文件的路径和模型参数。
>
> 另外，用户可能需要知道如何安装依赖或者环境配置，但问题只问了命令，所以可能不需要详细说明环境部分。但最好还是给出完整的命令示例，包括参数，这样用户可以直接参考。比如：
>
> python3 mace/scripts/run_train.py \
>     --name='MACE_model' \
>     --model='MACE' \
>     --num_interactions=2 \
>     --num_channels=128 \
>     --max_L=2 \
>     --correlation=3 \
>     --E0s='average' \
>     --r_max=5.0 \
>     --train_file='../data/solvent_xtb_train_200.xyz' \
>     --valid_file='../data/solvent_xtb_test.xyz' \
>     --num_workers=4 \
>     --batch_size=10 \
>     --valid_batch_size=10 \
>     --max_num_epochs=1000 \
>     --loss='weighted' \
>     --error_table='PerAtomRMSE' \
>     --default_dtype='float32' \
>     --device='cuda'
>
> 同时需要提醒用户根据实际路径和需求调整参数，比如训练文件路径、批次大小等。另外，确保他们已经正确安装了MACE及其依赖项，并配置了CUDA环境。如果用户需要多节点运行，可能需要额外的参数，但当前问题只关注单节点，所以不需要涉及那些内容。
> </think>
>
> MACE单节点运行的命令如下（基于文档中的示例配置）：
> ```bash
> python3 mace/scripts/run_train.py \
>     --name='MACE_model' \
>     --model='MACE' \
>     --num_interactions=2 \
>     --num_channels=128 \
>     --max_L=2 \
>     --correlation=3 \
>     --E0s='average' \
>     --r_max=5.0 \
>     --train_file='../data/solvent_xtb_train_200.xyz' \
>     --valid_file='../data/solvent_xtb_test.xyz' \
>     --num_workers=4 \
>     --batch_size=10 \
>     --valid_batch_size=10 \
>     --max_num_epochs=1000 \
>     --loss='weighted' \
>     --error_table='PerAtomRMSE' \
>     --default_dtype='float32' \
>     --device='cuda'
> ```
>
> ### 关键参数说明：
> 1. **模型配置**：`--model='MACE'` 指定模型类型，`--num_interactions` 和 `--num_channels` 定义模型结构。
> 2. **训练数据**：`--train_file` 和 `--valid_file` 需替换为实际的训练/验证数据路径。
> 3. **设备设置**：`--device='cuda'` 表示使用GPU加速（需确保CUDA环境配置正确）。
> 4. **其他参数**：如 `--batch_size`、`--max_num_epochs` 等需根据硬件资源和任务需求调整。
>
> ### 注意事项：
> - 需提前安装MACE依赖（如`ase`、`torch`等），并配置好DCU/GPU环境。
> - 若需分布式训练（多节点/多卡），需结合`torchrun`和SLURM配置（文档中提供了多节点适配示例）。

##### 使用案例2

```
query：Lammps在HIP上的编译命令是什么？
```

> [ANSWER]
> <think>
> 好的，用户问的是Lammps在HIP上的编译命令是什么。我需要先查看提供的知识库内容，找到相关的编译命令。
>
> 在知识库中，有一个名为“Lammps编译命令.docx”的文件，里面详细记录了使用HIP进行编译的cmake命令。具体来说，用户需要的是HIP部分的编译指令。
>
> 打开该文件后，可以看到HIP编译的cmake命令，包括各种参数如-DCMAKE_CXX_COMPILER=hipcc、-DHIP_ARCH=gfx936等。需要将这些参数整理成用户容易理解的格式，并确保没有遗漏关键部分。
>
> 同时，需要注意用户可能需要的不仅仅是命令本身，可能还需要一些解释，比如各个参数的作用，或者编译后的安装路径。不过根据问题，用户主要询问的是编译命令，所以重点放在命令的正确性上。
>
> 另外，检查是否有其他相关文件提到Lammps的编译，比如是否有不同版本或不同环境下的编译命令。但根据现有知识库，只有这一个文件相关，所以主要参考这个。
>
> 确认命令中的路径是否正确，比如-DCMAKE_INSTALL_PREFIX=./lammps-install，用户可能需要根据实际情况调整路径。此外，确保所有必要的参数都已包含，如启用GPU支持、指定HIP架构等。
>
> 最后，将编译命令以清晰的方式呈现给用户，并可能附上简要说明，帮助用户理解每个参数的作用，确保他们能够正确执行编译过程。
> </think>
>
> 在HIP架构下编译Lammps的cmake命令如下：
>
> ```bash
> cmake -C ../cmake/presets/kokkos-hip.cmake \
>         -C ../cmake/presets/most.cmake   \
>         -C ../cmake/presets/hip.cmake \
>         ../cmake  \
>         -DCMAKE_INSTALL_PREFIX=./lammps-install \
>         -DCMAKE_CXX_COMPILER=hipcc \
>         -DCMAKE_C_COMPILER=hipcc  \
>         -DLAMMPS_MACHINE=mpi  \
>         -DBUILD_SHARED_LIBS=on  \
>         -DBUILD_MPI=yes -DBUILD_TOOLS=yes \
>         -DFFT=FFTW3    \
>         -DFFTW3_LIBRARY=/public/home/hpc_test/compiler/fftw-3.3.8/double/gnu/lib/libfftw3.so   \
>         -DFFTW3_INCLUDE_DIR=/public/home/hpc_test/compiler/fftw-3.3.8/double/gnu/include/   \
>         -DPKG_GPU=yes \
>         -DGPU_API=hip  \
>         -DHIP_ARCH=gfx936 \
>         -DKokkos_ARCH_gfx936=ON
> ```
>
> 关键参数说明：
> 1. `-DHIP_ARCH=gfx936`：指定目标DCU架构型号
> 2. `-DGPU_API=hip`：启用HIP后端
> 3. FFTW3路径需要根据实际环境调整
> 4. `PKG_GPU=yes`：启用GPU加速功能
> 5. 安装路径可通过`-DCMAKE_INSTALL_PREFIX`参数自定义
>
> 编译完成后需执行`make`和`make install`进行构建和安装。实际使用时需要确保HIP编译环境（hipcc）和相关依赖库已正确安装。

相关回复内容都是从我们的知识库文档中检索回复，可以大幅度提升DCU计算平台的使用效率。

#### 功能二：蛋白质预测agent服务

本项目基于 vLLM 部署了高效的大语言模型推理服务，并在其之上构建了一个专注于蛋白质结构预测的智能 Agent 系统。该系统结合多种专业工具，集成了 AlphaFold3 的蛋白质结构推理能力，能够支持从蛋白质序列到三维结构的自动预测流程，面向生物计算、药物设计和结构生物学等科研场景。

Agent 以大语言模型为核心，通过 Tool 使用机制调用 AlphaFold3 推理接口，使用户能够以自然语言直接发起结构预测请求，例如“请预测这个蛋白的结构”或“帮我分析一个突变对结构的影响”，系统会智能解析、调用工具并返回结构可视化结果或 PDB 文件链接。整体架构兼具灵活性与可扩展性，可进一步支持结构分析、功能注释、数据库检索等插件能力。

通过该项目，我们实现了蛋白质结构预测流程的智能化与自动化，探索了大模型在生命科学领域的应用边界，降低了生物结构建模的技术门槛，提升了科研效率。

##### 使用案例

user query: 请帮我预测蛋白质结果，文件路径是/work/home/onescience2025/panpy/af3/alphafold3/af_input/7r6r_data.json

> bot response:
> [TOOL_CALL] print_wait
> {}alphafold3正在推理，请等待
>
> [TOOL_RESPONSE] print_wait
> {output: "alphafold3正在推理，请等待"}
> 已经开始蛋白质预测，请稍候。您的预测结果将保存在以下路径：/work/home/onescience2025/panpy/af3/alphafold3/output/7r6r_result.pdb。预测完成后，您想要查看可视化结果吗？



user query: 请帮我预测蛋白质结果，文件路径是/work/home/onescience2025/panpy/af3/alphafold3/af_input/7r6r_data.json

> bot response:
> [TOOL_CALL] af3_infer
> {"input_json_file": "/work/home/onescience2025/panpy/af3/alphafold3/af_input/7r6r_data.json"}
> [TOOL_RESPONSE] af3_infer
> {state: "done", result: "af3 results in ./af_output"}
> 蛋白质预测已完成，预测结果保存在：/work/home/onescience2025/panpy/af3/alphafold3/output/7r6r_result.pdb。您想要查看可视化结果吗？



请你帮我把可视化结果放到这个路径下/work/home/onescience2025/deepseek/agent/qwenagent_demo

> bot response:
> [TOOL_CALL] af3_show
> {"file_location": "/work/home/onescience2025/deepseek/agent/qwenagent_demo"}
> [TOOL_RESPONSE] af3_show
> {state: "done", result: "/work/home/onescience2025/deepseek/agent/qwenagent_demo/f83f3dc4be.html"}
> 可视化结果已生成，保存在路径：/work/home/onescience2025/deepseek/agent/qwenagent_demo/f83f3dc4be.html。

<<<<<<< HEAD
=======
#### 功能三：科研任务Agent服务
本项目基于 vLLM 部署了高效的大语言模型推理服务，并在其之上构建一套通用智能体系统。该系统旨在集成科研领域工具、文献和数据以支持科研任务的研发、知识的获取和疑难问题的解决。
目前该系统已经集成了molsculptor工具，可通过该工具进行分子结构预测。

##### 使用案例
> from agent import OnescienceAgent
> agent = OnescienceAgent(job_name="small_molecule_design", llm_server="http://a02r2n09:8000/v1", log_dir="./logs")
> agent.run("请使用2个搜索步数帮我设计一个蛋白小分子结构，各参数初始化的配置文件路径为'./application/molsculptor/config.ini")

实际应用的过程中llm_server地址需要根据实际地址进行修改。执行的任务如果有配置文件，请输入正确的路径。

>>>>>>> new_manual-biao








