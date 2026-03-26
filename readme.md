# OneScience 文档工程（onescience-doc）

`onescience-doc` 是 OneScience 项目的专用文档仓库，专注于生成和维护用户手册、安装指南、开发案例、模块说明、数据说明等内容。该工程基于 Sphinx 构建，输出静态文档用于网站发布（如 ReadTheDocs、GitHub Pages）。

## 目录

- [项目概述](#项目概述)
- [仓库结构](#仓库结构)
- [快速开始](#快速开始)
- [文档编写](#文档编写)
- [文档构建](#文档构建)
- [自定义配置](#自定义配置)
- [注意事项](#注意事项)
- [贡献指南](#贡献指南)
- [常见问题](#常见问题)
- [参考资料](#参考资料)

## 项目概述

`onescience-doc` 是 OneScience 项目的文档支持仓库。

目标：

- 提供统一的文档体系，覆盖从安装、入门、API、模型、数据到开发规范
- 支持中文说明，并兼容英文术语与国际化
- 自动化构建与预览提效
- 支持团队协作与贡献流程

## 仓库结构

```
onescience-doc/                   
├── image/                        # 文档中引用图片资源
├── images/                       # 备用图片资源
├── source/                       # 文档源文件目录（rst/markdown）
│   ├── index.rst                 # 文档入口
│   ├── 安装手册/                 # 安装、环境配置、运行依赖、平台适配
│   ├── 开发案例/                 # 示例代码、快速启动流程、训练/推理脚
│   ├── 模块列表/                 # 模块接口、API 说明、自动生成模块文
│   ├── 热点模型/                 # 核心模型介绍（如 Pangu、UNet 等）
│   └── 数据说明/                 # 数据集描述、格式要求、预处理方法
├── generate_docs.sh              # 一键生成脚本
├── Makefile                      # 构建入口
├── PROJECT_STRUCTURE.md          # 项目结构说明 
├── QUICKSTART.md                 # 快速开始文档
├── requirements.txt              # 依赖列表
└── readme.md                     # 当前说明文档
```

## 快速开始

### 安装方法

1. 克隆仓库：

```bash
git clone https://github.com/hpccube/OneScience-doc.git
cd onescience-doc
```

2. 安装依赖：

```bash
pip install -r requirements.txt
```

3. 生成文档：

```bash
make html
```

4. 查看文档：

```bash
open build/html/index.html  # Mac
xdg-open build/html/index.html  # Linux
start build/html/index.html  # Windows
```

5. 本地预览：

```bash
python -m http.server --directory build/html 8000
# 浏览器打开 http://localhost:8000
```

## 文档编写

- `source/index.rst`：文档入口
- `source/安装手册/`：安装与环境配置
- `source/开发案例/`：示例代码与使用流程
- `source/模块列表/`：模块目录与接口说明
- `source/热点模型/`：高频模型说明
- `source/数据说明/`：数据集、预处理与标准

### 写作规范

- 文字首选中文，英文术语保持清晰
- 代码和配置用代码块展示（Markdown/RestructuredText）
- 新增页面必须在相关 `toctree` 中注册
- 文档中添加必要示例（运行命令、完整代码片段、输出说明）
- Docstring 用 Google 或 NumPy 风格，兼容 Sphinx `autodoc`（`napoleon`）

### 注释格式说明

#### reStructuredText 风格

```python
def my_function(param1, param2):
    """
    函数简短描述
    
    :param param1: 参数1的说明
    :type param1: str
    :param param2: 参数2的说明
    :type param2: int
    :return: 返回值说明
    :rtype: bool
    """
    pass
```

#### Google 风格

```python
def my_function(param1, param2):
    """函数简短描述
    
    Args:
        param1 (str): 参数1的说明
        param2 (int): 参数2的说明
    
    Returns:
        bool: 返回值说明
    """
    pass
```

### 如何添加自己的模块？

#### 步骤 1：在 source/ 下创建你的文档文件

```markdown
# source/my_module.md
# 我的模块说明

## 功能描述

这个模块用于...

## 使用示例

```python
from onescience.modules.my_module import my_function

result = my_function(x)
```


#### 步骤 2：添加到模块列表

编辑 `source/模块列表/index.md`，添加：

```markdown
- [my_module](my_module.md)
```

#### 步骤 3：重新生成文档

```bash
make html
```

生成 API 文档时使用：

```bash
cd docs
sphinx-apidoc -f -e -M -o source/ ../src/
```

参数说明：
- `-e`：每个模块单独一个文件（重要！）
- `-M`：将模块文档放在模块同名目录中

## 文档构建

### 一键脚本（推荐）

`generate_docs.sh` 脚本会自动执行以下步骤：

```bash
#!/bin/bash

# 检查并安装 Sphinx
if ! command -v sphinx-build &> /dev/null
then
    echo "⚠️  Sphinx 未安装，正在安装..."
    pip install sphinx sphinx-rtd-theme --break-system-packages
fi

# 生成 API 文档
cd docs
sphinx-apidoc -f -o source/ ../src/

# 构建 HTML
echo "📝 正在生成文档..."
make html

# 成功后打开浏览器
if [ $? -eq 0 ]; then
    echo "✅ 文档生成成功！"
    echo "📄 文档位置: docs/build/html/index.html"
    # 尝试自动打开浏览器（Mac/Linux/Windows）
fi
```

运行脚本：

```bash
bash generate_docs.sh
```

脚本功能：
- 检查并安装 Sphinx 和主题
- 自动生成 API 文档（从代码注释）
- 构建 HTML 文档
- 尝试在浏览器中打开结果

### 手动构建和常用技巧

基础构建命令：

```bash
make html          # 生成 HTML 文档
make clean         # 清理生成的文件
make latexpdf      # 生成 PDF 文档（需要 LaTeX）
make linkcheck      # 检查文档链接
```

#### 实时预览（推荐）

```bash
pip install sphinx-autobuild
sphinx-autobuild source build/html
```

访问 http://127.0.0.1:8000，修改代码后自动刷新！

#### 更换主题

编辑 `source/conf.py`：

```python
# 安装主题
# pip install sphinx-rtd-theme

# 修改配置
html_theme = 'sphinx_rtd_theme'
```

流行主题：
- `alabaster`（默认）
- `sphinx_rtd_theme`（Read the Docs 风格）
- `pydata_sphinx_theme`
- `furo`

### 线上部署建议

- 连接 GitHub Actions/CI，执行 `make html` 并将 `build/html` 部署到 GitHub Pages
- 或配置 ReadTheDocs 直接拉取 `source/` 并构建

### 高级命令

```bash
# 自动扫描生成 API 文档
sphinx-apidoc -f -o source/ ../src/

# 多层模块结构的 API 生成（每个模块单独文件）
sphinx-apidoc -f -e -M -o source/ ../src/
```

## 自定义配置

可以在 `source/conf.py` 中：
- 修改主题：`html_theme = 'sphinx_rtd_theme'`
- 添加扩展：在 `extensions` 列表中添加
- 配置 autodoc 行为：修改 `autodoc_default_options`
- 启用中文支持：`language = 'zh_CN'`

## 注意事项

1. **确保路径正确**：`conf.py` 中的 `sys.path.insert(0, ...)` 必须指向源代码目录
2. **必须使用 docstring**：只有三引号的文档字符串会被提取，普通注释 `#` 不会
3. **模块可导入**：代码必须能被正常导入，否则 autodoc 无法工作
4. **中文支持**：在 `conf.py` 中设置 `language = 'zh_CN'`

## 贡献指南

1. Fork -> 新分支 `feat/docs/<topic>`
2. 补充文档及示例
3. 运行测试（若有）：`pytest tests/`
4. 提交 PR（标题 `docs: <描述>`）
5. CI 通过后合并

## 常见问题

- `make html` 失败：安装 `Sphinx`、`sphinx-rtd-theme`、`myst-parser`、`sphinx-autobuild`
- 导入模块失败：确认 `source/conf.py` 中增加 `sys.path.insert(0, os.path.abspath('../../src'))`
- 文档内容未更新：请执行 `make clean` 后再 `make html`
- 文档是空的/没有内容？检查 docstring（三引号），不是 # 注释
- 中文显示乱码？在 `source/conf.py` 中设置 `language = 'zh_CN'`
- 缺少第三方库？在 `source/conf.py` 中 mock 导入：`autodoc_mock_imports = ['numpy', 'pandas', 'tensorflow']`

## 参考资料

- Sphinx 官网：https://www.sphinx-doc.org/
- Sphinx reStructuredText：https://www.sphinx-doc.org/en/master/usage/restructuredtext/basics.html
- autodoc 扩展：https://www.sphinx-doc.org/en/master/usage/extensions/autodoc.html
- ReadTheDocs 主题：https://sphinx-rtd-theme.readthedocs.io/
- Conventional Commits：https://www.conventionalcommits.org/
