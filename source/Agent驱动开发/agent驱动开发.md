# 使用OneScience驱动开发指南

## 开通计算资源

  * OneScience支持在国产算力平台上进行开发，可以注册使用[国家超算互联网算力资源](https://www.scnet.cn/)后，在超算互联使用算力;
  * 请联系文档下方支持人员，进行算力支持；

## 开发说明

**思路说明**

  * OneScience驱动开发的核心思路是通过编写需求prompt的方式，来驱动智能体对Science模型自动化构建开发。
  * OneScience工程中内嵌组件、数据、模型知识库，智能体能够根据需求prompt中的信息，自动调用对应的能力，该能力可以大幅度提升智能体对Science的代码理解和生成能力，确保生成工程的正确性和确定性。
  * prompt需要包含明确的任务目标、相关的技能和知识库路径，并且需要遵守对应智能体的prompt规范。
  * 智能体会根据需求prompt中的信息，自动调用对应的技能，完成任务。
  * 生成后的工程，可以在OneScience运行环境进行调试和验证，确保功能的正确性和性能的优化。(**具体OneScience环境安装可参考安装手册**)

**具体流程**

以下内容需在 **登录节点** 在执行:
  * mkdir MyProject
  * cd MyProject
  * git clone https://gitee.com/onescience-ai/onescience.git
  * cd onescience
  * git clone https://gitee.com/onescience-ai/oneskills.git

**能力说明**
  * **onescience**：核心框架（智能体调度、执行引擎）
  * **oneskills**：技能库（Skills + Prompts）

项目下载完成后,即可在多种智能体中使用OneScience驱动开发。

## 基于TRAE开发
### 开发流程

* [前往官网](https://www.trae.cn/) 下载最新版 Trae，完成后注册并登录Trae

   <div align="center">
     <img src="../_static/login_trae.png" width="300" height="250" alt="Trace">
   </div>

* 登录后，在Trae中配置SCNET登录节点远程SSH连接

   <div align="center">
     <img src="../_static/scnet_ssh.png" width="300" height="350" alt="Trace">
   </div>

* 在获取计算资源后，例如核心节点【分区一】资源，打开命令行工具，进入核心节点分区一，如上图，点击左上角SSH连接按钮，下载密钥，并在Trae中配置SSH远程连接:

   <div align="center">
     <img src="../_static/ssh_config.png" width="400" height="250" alt="Trace">
   </div>
* 在Trae的远程资源管理器中打开 刚才配置的Host. 并打开上面下载的onescience项目目录。如图界面所示:

   <div align="center">
     <img src="../_static/fullscren.png" width="400" height="250" alt="Trace">
   </div>
**现在就可以在右侧 交互界面中使用 Trae+OneScience开发了，推荐开发方式：Code Solo 模式**

### 案例展示

#### 案例1: 将Pangu-weather中的Swin-Transformer Fuser替换为 FourCastNet的AFNO

**编写需求prompt**

```markdown
基于./oneskills/trae/task/SKILL.md中的工作流执行以下任务：

分析当前项目，将Pangu-Weather模型中的Swin-Transformer Fuser模块替换为FourCastNet的AFNO（Adaptive Fourier Neural Operator）模块，并将改造完成的完整模型代码保存至./models/hybrid_pangu_fourcastnet.py文件中。
```

之后将上述的prompt复制到Trae的对话框中，点击执行按钮，即可开始执行任务。

智能体会读取`./oneskills/trae/task/SKILL.md`文件中的工作流定义，根据prompt中的任务目标，自动调用对应的技能，完成任务。

如果需要使用额外的技能或者知识，可在prompt中加入新增技能和知识库路径并说明任务执行的过程要使用提供的技能和知识。


#### 案例2: 将Pangu的encode和FuXi的decoder拼接

**编写需求prompt**

```markdown
基于 ./oneskills/trae/task/SKILL.md 中的工作流执行以下任务：

分析项目中Pangu模型和FuXi模型，将Pangu的encoder和FuXi的decoder拼接，构建一个拼接模型，并将拼接完成的完整模型代码保存至 ./models/pangu_fuxi.py 文件中。
```

其它同案例1。

## 基于codex开发
###  codex安装

```
npm install -g @openai/codex
```
**编辑文件 ~/.codex/config.toml**

```
model_provider = "openai"
# 可配置使用的模型
model = "gpt-5"
# 可配置high medium low minimal
model_reasoning_effort = "high"
disable_response_storage = true

[model_providers.openai]
name = "openai"
base_url = "https://api.openai.com/v1"(若使用国内中转需替换为响应的url)
wire_api = "chat"
requires_openai_auth = true
http_headers = { Authorization = "Bearer OPENAI_API_KEY" }
```

**编辑文件 ~/.codex/auth.json**
```json
{
  "OPENAI_API_KEY": "替换为您的API Key"
}
```


**验证配置情况**

可以提个简单需求进行交互

``` bash
codex
```

**VScode 插件**

在VScode中安装codex插件，即可在VScode中使用codex进行开发。
如图，插件安装完成之后右上角会有相关图标，点击即可使用。

   <div align="center">
     <img src="../_static/codex.png" width="400" height="250" alt="Trace">
   </div>

### 开发案例与建议
#### 案例1： 生成一个基于开源模型构建一个全球+区域的天气预报系统

**需求场景**：我想要一个基于开源模型构建一个全球+区域的天气预报系统。使用 FourCastNet 官方开源权重中最后一层的全球特征，同时，提供局部区域的气象数据及相关经纬度信息进行区域映射，训练一个能够融合全球特征的FourCastNet模型进行高分辨率预测。

**编写需求prompt,如下:**
```markdown
在当前目录下，我想基于开源模型构建一个全球+区域的天气预报系统。使用 FourCastNet 官方开源权重中最后一层的全球特征，同时，提供局部区域的气象数据及相关经纬度信息进行区域映射，训练一个能够融合全球特征的FourCastNet模型进行高分辨率预测。权重在路径/onescience/examples/earth/fourcastnet/data/checkpoints/model_bak.pth，区域的经纬度范围是lat_range:[-20, 20], lon_range:[70, 80]，fourcastnet模型在路径/onescience/src/onescience/models/fourcastnet，同时检索用到的modules，严格遵守 .oneskills/.claude/prompt.md
```

将上述的prompt复制到codex插件对话框中，点击发送按钮，即可开始执行任务。

智能体会根据prompt.md的指令读取`./oneskills/.claude`目录下的context.md和architecture.md文件, 并根据文件内容进行任务规划，最后根据任务规划进行开发。

## Claudecode安装

```bash
npm install -g @anthropic-ai/claude-code
```

**验证安装情况**

```bash
claude --version
```

**相关配置**

```bash
echo 'export ANTHROPIC_BASE_URL=https://xxx"' >> ~/.bashrc
echo 'export ANTHROPIC_AUTH_TOKEN="替换为您的API Key"' >> ~/.bashrc

source ~/.bashrc
```

**验证配置情况**

可以提个简单需求进行交互
``` bash
claude chat
```

**VScode 插件**
在VScode中安装claudecode插件，即可在VScode中使用claudecode进行开发。
如图，插件安装完成之后右上角会有相关图标，点击即可使用。

   <div align="center">
     <img src="../_static/claudecode.png" width="400" height="250" alt="Trace">
   </div>

###  开发案例与建议
####  案例1：将 Pangu-weather 中的 Swin-Transformer Fuser 替换为 FourCastNet的AFNO

编写需求prompt
```markdown
将Pangu-weather中的Swin-Transformer Fuser替换为 FourCastNet的AFNO，生成一个新模型pangu-afno，严格遵守.oneskills/.claude/prompt.md
```

将上述的prompt复制到claudecode插件对话框中，点击发送按钮，即可开始执行任务。

智能体会根据prompt.md的指令读取`./oneskills/.claude`目录下的context.md和architecture.md文件, 并根据文件内容进行任务规划，最后根据任务规划进行开发与code review，确保代码的质量。

####  案例2：将Pangu的 encoder和FuXi的decoder拼接

编写需求prompt
```markdown
将pangu-weather的encoder和FuXi的decoder拼接，生成一个新的模型pangu_fuxi，严格遵守.oneskills/.claude/prompt.md
```

将上述的prompt复制到claudecode插件对话框中，点击发送按钮，即可开始执行任务。

智能体会根据prompt.md的指令读取`./oneskills/.claude`目录下的context.md和architecture.md文件, 并根据文件内容进行任务规划，最后根据任务规划进行开发与code review， 确保代码的质量。

## 支持人员联系方式

<div align="center">
  <img src="../_static/WeChat.jpg" width="300" height="400" alt="XiHe 复现结果对比">
</div>