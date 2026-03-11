> # OneScience 开发者手册
>

> 版本：v1.0
> 更新时间：2025-07-05



## 1. 项目简介

OneScience是基于先进的深度学习框架打造的科学计算工具包，旨在通过一系列高度集成的组件加速科学研究和技术开发进程。该工具包包括前沿的数据集、基础模型、预训练模型以及前后处理工具，支持地球科学（气象、海洋）、生命信息（蛋白质、基因）、计算流体、工业仿真以及材料化学等多个领域的研究。



## 2.系统架构概览

```
OneScience
|——example
|——|—— earth
|——|—— biology
|——|—— chemistry
|——|—— cfd
|——|—— ...
|——src
|——|—— onescience
|——|——|—— datapipes (包含各领域数据处理接口)
|——|——|—— models
|——|——|—— metrics (评估模型性能等相关指标代码)
|——|——|—— modules
|——|——|—— distributed (并行策略相关代码)
|——|——|—— utils
|——|—— agent
|——|—— |—— RAG
|——|—— |—— SFT
|—— doc
|—— tests
|—— benchmark
|—— setup.py
|—— README.md
```



## 3. 开发环境规范

- Python 版本：推荐使用 Python 3.10
- 包管理工具：pip
- 代码版本控制：Git
- 环境配置：使用 `.env` 文件存储环境变量
- 测试框架：`pytest`



新一代机器开发测试（内部）：

账号：onescience2025

队列：project

代码运行环境，计算节点：

```bash
conda activate onescience
module load sghpc-mpi-intel/25.6
# source .env # 根据当前环境修改文件中数据集以及模型权重文件目录环境变量
export ONESCIENCE_DATASETS_DIR="/public/onestore/onedatasets"
export ONESCIENCE_MODELS_DIR="/public/onestore/onemodels"
```

## 4. 编码规范

### Python 编码规范

- 代码格式需遵循 PEP8规范，使用 `black` 自动格式化代码。

  > vscode使用black自动格式化：
  >
  > vscode搜索并安装插件： Black Formatter
  >
  > 在项目根目录添加一个 `.vscode/settings.json` 文件
  >
  > ```json
  > {
  >   "editor.formatOnSave": true,
  >   "[python]": {
  >     "editor.defaultFormatter": "ms-python.black-formatter"
  >   }
  > }
  > ```

- 函数与类尽量添加类型注解

## 5. Git 提交规范

采用 Conventional Commits 规范：

```bash
<type>(<scope>): <short description>
```

### type 类型

| 类型     | 含义               |
| -------- | ------------------ |
| feat     | 新功能             |
| fix      | 修复问题           |
| docs     | 修改文档           |
| style    | 格式变更           |
| refactor | 重构，无功能变化   |
| test     | 增加测试           |
| chore    | 工具或构建相关更改 |

### 示例

```
feat(agent): 添加生物学智能体接口
fix(api): 修复模型输出格式错误
docs(model): 补充 GPT-4 模型说明
```





## 6. 模块设计规范

### examples

目录下根据学科领域分为多个子目录，例如earth,，cfd等。子目录下为领域内模型目录，用模型名称命名, 目录下包含模型训练推理运行代码, 包括单节点运行代码,多节点运行需要有slurm运行脚本,notebook,以及项目readme文档,其它文件例如配置文件等. 保证用户在集群环境，scnet环境都能便捷运行。



核心组件

#### datapipes

包含各领域数据处理接口,建议以一类型数据为目录组织结构,方便用户数据集处理，以及二次开发，尽量不使用模型名组织目录．可以包含数据读写接口，数据前处理接口，模型dataloader接口等.

#### metrics

评估模型性能等相关指标代码

#### models

模型结构目录.主要包括模型组件,模型结构等.

#### modules



#### distributed

并行策略相关代码

#### utils

通用工具方法.暂时可以包含一些自定义的loss方法等.



## 7. 模型集成规范

### 模型命名与版本

- 命名规范

### 模型标准

```python

```

### 模型配置文件（YAML）

```
model_name: bio_gpt4_202507
```



## 8. 数据管理规范

- 所有训练数据必须存储在统一的存储目录下。

  **曙光新一代机器平台**

  公共数据目录： /public/onestore/onedatasets/{数据集名}

  公共模型目录： /public/onestore/onemodels/{模型名}/{模型版本}



## 9. Agent设计规范

- 使

## 10. 安全性与隐私保护

- 代码中不得出现敏感信息，不得出现企业内部节点，密码等信息。

## 11. 编译与测试方案

### **依赖管理**

当前项目版本依赖在requirements.txt和constraints.txt文件中管理.

为方便项目依赖以及版本管理，代码中one_deps列表中保存了项目依赖的所有库名以及版本信息，是项目依赖的全集。

basic_requires列变为项目基础依赖库名列变，代码将自动根据列表中的库名从one_deps中查找依赖。若当前依赖不在one_deps中，则需要添加完整库名以及版本到one_deps中。

earth_requires、bio_requires、cfd_requires、chemistry_requires等为各领域模型依赖库名列表，规则同basic_requires.



### **项目打包**

将项目编译打包为whl安装包，并上传pypi等开源第三库管理平台。

在开发环境中，确保安装了项目打包上传工具：

```bash
pip install setuptools wheel twine
```

编译打包：

```bash
python setup.py sdist bdist_wheel
#或
python setup.py bdist_wheel --python-tag cp310 --plat-name manylinux2014_x86_64
```

这时，编译打包好的whl包将生成存放在dist目录下。

上传至pypi（仅项目管理员可上传）：

```bash
twine upload dist/*
```



### 测试流程

#### 安装依赖

具体参考用户手册

```bash
pip install -r requirements.txt -c constraints.txt
```

#### 启动测试

```bash
pytest
```

## 12. 用户手册编写规范

1. 用户手册不针对特定环境、特定账号、特定绝对目录，文档中避免出现；
2. 通用环境问题，没必要写到手册中，手册中记录的问题，只与项目本身问题有关系；
3. 多学科案例，以在集群节点运行方式为主。超算互联网运行方式，只提供商品地址即可；
4. OneScience环境安装，在用户使用时已经安装，案例中，尽量不再增加额外安装；
5. OneScience基础包使用pip安装后，应用案例需要单独获取代码安装。若OneScience使用源码安装，则源码中包含案例；
6. 文档中的案例运行方法，首先需提交测试同事测试，运行方法等需要简洁清晰；
7. 每个模型原则上都需要有测试数据集，天津环境测试数据集暂时统一放；在/work/home/onescience2025/osdatasets 目录下；
8. 需要多节点运行的代码，项目中需要提供slurm脚本；
9. markdown尽量使用 typora编辑，方便查看最终效果；
10. markdown编写时，非代码部分尽可能不使用代码块，使用引用块或者其它标记；



## 13. 常见问题与排查



1. 合入模型如何长期维护，（版本发布，升级等问题）
2. 模型改造难度，和必要性；
3. 相对完善的框架实现的模型训练推理代码，如何合入；

无法短时间整理出代码逻辑，直接按照目录合入，破坏项目结构，不好维护。

