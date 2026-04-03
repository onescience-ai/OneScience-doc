# 基于 OneScience 的科学智能开发教程

## 1. 简介
在 **Vibe Coding** 时代，开发者不再纠结于枯燥的语法细节，而是通过 **自然语言编程** 直接将创意转化为逻辑。本教程旨在通过 **OneScience** 强大的科研数据与模型能力，在AI工具的辅助下，快速生成自己的AI4S代码。

git clone https://gitee.com/onescience-ai/onescience.git

git clone https://gitee.com/onescience-ai/oneskills.git

*   **关键词**：`Vibe Coding` (氛围编程)、`自然语言驱动`、`OneScience SDK`、`SCNet 算力`、`Trae AI 助手`

---

## 2. 环境搭建

### 2.1 整体流程介绍
本教程采用“本地 IDE 调度 + 远端算力执行”的架构，确保在享受 AI 极速编码的同时，拥有充足的科学计算性能。
1.  **第一步**：在本地 **VS Code** 中配置 **Trae AI 助手**，搭建高效的智能体开发交互环境。
2.  **第二步**：在 **SCNet**（超算网络）申请远端资源，创建一个标准的 **Notebook** 运行环境。
3.  **第三步**：配置 **SSH 远程连接** 与 **OneScience 运行环境**，将本地 VS Code 与 SCNet 算力无缝对接。

### 2.2 智能体环境 (VS Code + Trae)
为了实现自然语言驱动的代码生成与优化，我们利用 Trae 插件作为核心 AI 助手：

1.  **安装核心插件**：
    *   在 VS Code 插件市场搜索并安装 `Remote - SSH`（用于连接远端计算资源）。
    *   搜索并安装 `TRAE AI: Coding Assistant`（由 MarsCode 团队提供的官方插件）。
2.  **激活 Trae 助手**：
    *   点击侧边栏 **Trae 图标**，点击 **Login** 完成账号授权。

### 2.3 使用 SCNet 远程计算资源
科学计算通常需要高性能环境，SCNet 提供了便捷的 Notebook 及算力实例：

1.  **申请 Notebook 资源**：
    
    * 申请账户，登录超算互联网平台 (https://scnet.cn)
    
      <img src=".\image\image-20260403104809535.png" alt="image-20260403104809535" style="zoom:50%;" />
    
    * 进入“人工智能”标签，创建一个Notebook运行环境，
    
      <img src=".\image\image-20260403104922976.png" alt="image-20260403104922976" style="zoom:50%;" />
    
    * **配置建议**：选择包含 `PyTorch` 或 其他所需框架的基础镜像
    
      <img src=".\image\image-20260403105229723.png" alt="image-20260403105229723" style="zoom: 50%;" />
    
    * 完成远端计算环境创建与配置，并获取ssh链接信息。
    
      ![image-20260403105453926](.\image\image-20260403105453926.png)
    
      可以使用对应的ssh指令与密码在本地vscode配置远程连接。

### 2.4 环境配置与连接
将本地 VS Code 接入 SCNet，并初始化 OneScience 开发环境：

1.  **建立 SSH 连接**：
    
    * 在 VS Code 中按下 `F1` (或 `Ctrl+Shift+P`)，搜索 `Remote-SSH: Connect to Host...`。
    
    * 按照 `ssh root@ip -p port` 格式输入并连接。在上一节中的创建完成的远端环境可以直接拷贝相关指令。
    
      输入密码后，连接成功，
    
      <img src=".\image\image-20260403115907866.png" alt="image-20260403115907866" style="zoom:50%;" />
    
3.  **初始化 OneScience**：
    在 VS Code 集成终端中执行：
    
    ```bash
    # 安装 OneScience 核心依赖
    pip install onescience[all]
    ```

---

**环境已就绪！** 您现在可以在 Trae 窗口输入自然语言，开始您的 Vibe Coding 之旅。

## 3、基于onescience编写你的第一个科学智能程序；

### 3.1 使用自然语言基于oneskills快速生成代码

oneskills 是基于onescience的前端编程模块，用来嵌入在当前项目开发环境中的支持基于onescience的自然语言编程工具。

进入到已有项目目录或者新建一个项目目录，例如 mymodel。

1. **使用Trae打开项目目录** 

   <img src=".\image\image-20260403101508019.png" alt="image-20260403101508019" style="zoom:50%;" />

   在弹出的选择框里找到自己的项目文件夹，

   <img src=".\image\image-20260403101717006.png" alt="image-20260403101717006" style="zoom:50%;" />

   选择即可。

2. **打开终端，在终端下载oneskills到项目目录下**

   ```
   cd mymodel
   git clone https://github.com/onescience-ai/oneskills.git
   #若有需要智能体去阅读代码
   # git clone https://github.com/onescience-ai/OneScience.git
   ```

3. **通过在trae窗口与智能体自然语言交互，使用trae/task/react_prompt.md 中的skill，完成“将Pangu-Weather模型中的Swin-Transformer Fuser模块替换”代码生成**

   ```
   基于./oneskills/trae/task/react_prompt.md中的工作流执行以下任务：
   将Pangu-Weather模型中的Swin-Transformer Fuser模块替换为FourCastNet的AFNO（Adaptive Fourier Neural Operator）模块，并将改造完成的完整模型代码保存至当前项目hybrid_pangu_fourcastnet.py文件中。
   ```

   <img src=".\image\image-20260403103016866.png" alt="image-20260403103016866" style="zoom:50%;" />

   我们可以看到，智能体基于onescience生成了我们想要的代码，并能直接在国产加速卡环境上运行。

   ![hybrid_pangu_fourcastnet](.\image\hybrid_pangu_fourcastnet.PNG)

### 3.2 自定义skills

1. **当标准技能无法满足您的需求时，您可以创建自定义技能来扩展 onescience 框架的能力**

   自定义技能文件可以放在当前项目目录下（对目录没有强制要求），技能文件内容通常包括以下部分：

   - 名称（Name）
   - 描述（Description）
   - 输入输出定义
   - 实现逻辑（代码或调用接口）

   

2. **以气象模型组合适配的场景为例，编写skills并展示使用过程**

   ```
   ---
   name: model_adapter
   description: 通用气象AI模型组合适配器，用于统一不同模型模块的维度、变量和网格，支持模块组合、替换和特征融合。
   tags:
     - 气象AI
     - 模型组合
     - 适配器
   ---
   
   # 气象AI模型组合适配器
   
   ## 1. 技能目标
   提供一种通用方式，将不同气象AI模型（如 Fuxi、Pangu、FourCastNet、GraphCast）模块进行组合。核心目标：
   - **维度适配**：统一各模型输入/输出张量维度、变量集合、时间和空间结构。
   - **模块连接**：通过可插拔适配器实现异构模块无缝组合。
   - **保形与保真**：确保数值稳定性、可微分性及计算效率。
   
   ## 2. 适用场景
   - 异构编码器-适配器-解码器组合（如 Fuxi 编码器 + 适配器 + Pangu 解码器）。
   - 模块替换（如 FourCastNet 的 AFNO 层替换为 Pangu 的 3D Swin Transformer）。
   - 多模型特征融合和预训练模型拼接。
   
   ## 3. 输入与输出
   | 参数 | 类型 | 描述 |
   |------|------|------|
   | 输入张量 | torch.Tensor | 待组合模块的输出，包含 `(B, T, V, H, W)` 或类似布局 |
   | 输出张量 | torch.Tensor | 适配器处理后的张量，可直接作为下游模块输入 |
   
   ## 4. 通用适配流程
   1. **接口分析**：提取输入/输出维度、变量、时间/空间结构及归一化参数。
   2. **维度对齐**：
      - 变量差异 → 特征投影（`nn.Linear` 或 `1x1 Conv`）
      - 空间网格差异 → 插值（`grid_sample` / `xarray interp`）
      - 时间步差异 → 重塑或聚合
      - 张量顺序不同 → 使用 `einops.rearrange` 或 `torch.permute`
   3. **适配器设计**：
      - 独立 `nn.Module`，支持梯度回传
      - 可选可学习参数，用于优化变量映射
      - 内部记录每一步变换，便于调试
   4. **验证与测试**：
      - 输出形状检查
      - 数值范围检查
      - 单元和集成测试（前向传播无误）
   
   ## 5. 各模型典型特征
   - **Fuxi**：高斯网格 `(H=721, W=1440)`，约 70 个变量。
   - **Pangu**：高空+地面变量，使用高斯网格，变量布局略不同。
   - **FourCastNet**：规则网格 `(H=720, W=1440)`，20 个变量，无显式垂直维。
   - **GraphCast**：基于 GNN，均匀经纬网格，垂直层 L=37。
   
   > 适配要点：统一空间网格、变量维度、张量顺序，并根据目标模块位置编码要求调整。
   
   ## 6. 输出内容
   - **接口分析表**：模块名称、输入/输出形状、变量列表、网格类型。
   - **适配流程图**：展示数据流、适配器位置和操作。
   - **验证清单**：形状检查点、数值测试和单元测试建议。
   
   ```

   如上完成了自定义的skills编写 ./self_skills/earth_skill.md。

3. **使用自定义的skills**

   在trae对话窗口中，使用自然语言与trae对话，

   ```
   基于 ./oneskills/trae/task/react_prompt.md 中定义的工作流执行以下任务：
   
   ## 任务目标
   对 Pangu-Weather 模型进行结构改造，将其中的 Swin-Transformer Fuser 模块替换为 FourCastNet 中的 AFNO（Adaptive Fourier Neural Operator）模块，并生成完整模型实现代码。
   
   ## 执行约束
   - 必须加载并使用 ./self_skills/earth_skill.md 中定义的技能，以辅助模型结构理解、气象数据处理或模块实现
   ```

   和其它案例使用skill一样，将上述prompt提交到Trae对话框中，就可以使用自己的skill完成代码生成了。

4. 在终端直接运行生成的代码

   ![hybrid_pangu_fourcastnet](.\image\hybrid_pangu_fourcastnet.PNG)

   
