OneScience
===========

OneScience 是基于先进深度学习框架打造的科学计算平台，
聚焦加速科学研究与技术开发进程，深度支持地球科学、生命信息、计算流体、
工业仿真、材料化学等多领域研究。平台提供标准化的数据集接口、丰富的模块组件、高效
的科学计算与数据处理库及各领域的热点 SOTA 模型，兼备便利的使用安装。
用户可依托现有数据与模块快速搭建自有模型，也能便捷调用前沿热门模型，
实现模型开发与应用的高效灵活落地。

项目包含了如下模块:

* **onescience.modules** - 积木式基础模块组件库，涵盖 Attention、Transformer、Encoder/Decoder、Embedding、Sample 等 15+ 类共百余种可复用组件
* **onescience.models** - 各领域热点 SOTA 模型，包含地球科学（Pangu、XiHe、FuXi 等）、生命信息（Protenix、Evo2）、材料化学（MACE）、计算流体（CFD Benchmark）等
* **onescience.datapipes** - 标准化数据集接口，支持 ERA5、CMEMS 等主流科学数据格式的统一加载与预处理
* **onescience.utils** - 科学计算辅助工具，包含数据处理、分布式训练、环境变量管理等通用工具函数

项目架构
--------

.. image:: ./source/_static/struct.png
   :alt: 这是一个示例图片
   :width: 600px
   :align: center

项目地址
--------

github开源地址::

   https://github.com/hpccube/OneScience

gitee开源地址::

   https://gitee.com/hpccube/onescience


模块文档
--------

.. toctree::
   :maxdepth: 4
   :caption: OneScience文档:

   安装手册/index
   模块列表/index
   热点模型/index
   开发案例/index
   Agent驱动开发/index
   模块知识库/index
   数据说明/index

索引和表格
==================

* :ref:`genindex`
* :ref:`modindex`
* :ref:`search`
