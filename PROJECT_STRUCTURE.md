# OneScience 文档工程结构

## 项目概述

这是一个基于 Sphinx 的 Python 文档生成项目，用于为 OneScience 科学计算框架生成在线文档。

## 目录结构

```
onescience-document/
├── online/                              # 主要工作目录
│   ├── OneScience-Online-Document/      # 完整文档项目
│   │   ├── docs/                        # Sphinx 文档目录
│   │   │   ├── source/                  # 文档源文件（.rst）
│   │   │   │   ├── conf.py              # Sphinx 配置文件
│   │   │   │   ├── index.rst            # 文档首页
│   │   │   │   ├── 安装手册/            # 安装指南
│   │   │   │   ├── 开发案例/            # 开发示例
│   │   │   │   ├── 数据说明/            # 数据文档
│   │   │   │   └── 模块列表/            # API 模块文档
│   │   │   └── build/                   # 生成的文档输出
│   │   │       ├── html/                # HTML 格式文档
│   │   │       └── doctrees/            # 文档树缓存
│   │   ├── images/                      # 图片资源
│   │   └── generate_docs.sh             # 文档生成脚本
│   ├── readme.md                        # 使用说明
│   ├── QUICKSTART.md                    # 快速开始指南
│   └── requirements.txt                 # Python 依赖
│
├── online-ori/                          # 原始参考项目
│   └── sphinx_demo_project/             # Sphinx 示例项目
│
├── build/                               # 构建输出目录
│   └── html/                            # 生成的 HTML 文档
│
├── docs/                                # 文档静态文件（已生成）
│   ├── _static/                         # 静态资源（JS/CSS）
│   ├── _sources/                        # 源文件副本
│   └── *.html                           # HTML 页面
│
└── test/                                # 测试目录
```

## 核心组件说明

### 1. 文档源文件 (`online/OneScience-Online-Document/docs/source/`)
- **conf.py**: Sphinx 配置文件，定义主题、扩展、路径等
- **index.rst**: 文档主页，包含目录树
- **安装手册/**: GPU/DCU 安装指南
- **开发案例/**: 快速开始和使用示例
- **数据说明/**: 数据格式和说明文档
- **模块列表/**: 自动生成的 API 文档

### 2. 构建系统
- **generate_docs.sh**: 自动化文档生成脚本
- **Makefile**: Sphinx 标准构建文件（Linux/Mac）
- **make.bat**: Windows 构建脚本

### 3. 输出目录
- **build/html/**: 最终生成的 HTML 文档
- **docs/**: 部署用的静态文档（可能用于 GitHub Pages）

## 工作流程

```
源代码 (Python)
    ↓
  docstring 注释
    ↓
sphinx-apidoc 扫描
    ↓
生成 .rst 文件
    ↓
Sphinx 构建
    ↓
HTML 文档输出
```

## 技术栈

- **Sphinx**: 文档生成工具
- **reStructuredText**: 文档标记语言
- **sphinx-rtd-theme**: Read the Docs 主题
- **autodoc**: 自动从 Python 代码提取文档
- **napoleon**: 支持 Google/NumPy 风格的 docstring

## 使用方式

1. **安装依赖**
   ```bash
   pip install -r online/requirements.txt
   ```

2. **生成文档**
   ```bash
   cd online/OneScience-Online-Document
   ./generate_docs.sh
   ```

3. **查看文档**
   ```bash
   # 打开生成的 HTML
   open docs/build/html/index.html
   ```

## 项目特点

- ✅ 支持中文文档
- ✅ 自动从代码生成 API 文档
- ✅ 多层级模块结构
- ✅ 包含安装、开发、数据说明等完整文档
- ✅ 使用 Read the Docs 主题，界面美观
