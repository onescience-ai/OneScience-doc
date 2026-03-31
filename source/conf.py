# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

import os
import sys

# 添加项目源码路径，使 Sphinx 能够找到并导入模块
sys.path.insert(0, os.path.abspath('../../src'))
sys.path.insert(0, os.path.abspath('/public/home/easyscience2024/biao.liu/onescience-doc/onescience/src'))
sys.path.insert(0, os.path.abspath('/public/home/easyscience2024/biao.liu/onescience-doc/onescience/src/onescience/modules'))
sys.path.insert(0, os.path.abspath('/public/home/easyscience2024/biao.liu/onescience-doc/onescience/src/onescience/'))

project = 'OneScience使用文档'
copyright = '2026, SuGon'
author = 'Biao Liu'
release = '0.2.0'

extensions = [
    'sphinx.ext.autodoc',      # 核心扩展：从 docstring 自动生成文档
    'sphinx.ext.napoleon',     # 支持 Google 和 NumPy 风格的 docstring
    'sphinx.ext.viewcode',     # 添加查看源代码的链接
    'sphinx.ext.intersphinx',  # 链接到其他项目的文档
    'sphinx.ext.todo',         # 支持 TODO 标记
    'sphinx.ext.coverage',     # 文档覆盖率检查
    'myst_parser',             # 支持自定义参数名称
]

source_suffix = {
    '.rst': 'restructuredtext',
    '.md': 'markdown',
}

myst_enable_extensions = [
    "dollarmath",        # 支持 $ 数学公式
    "amsmath",           # 支持高级数学
    "deflist",           # 支持定义列表
    "fieldlist",         # 支持字段列表
    "html_admonition",   # 支持 HTML 风格的提示框
    "html_image",        # 支持 HTML 图片
    "colon_fence",       # 支持 ::: 代码块
    "smartquotes",       # 智能引号
    "replacements",      # 文本替换
    "linkify",           # 自动识别链接
    "strikethrough",     # 支持删除线
    "tasklist",          # 支持任务列表
]

# Napoleon 设置
napoleon_google_docstring = True
napoleon_numpy_docstring = True
napoleon_include_init_with_doc = True
napoleon_include_private_with_doc = False
napoleon_include_special_with_doc = True
napoleon_use_admonition_for_examples = False
napoleon_use_admonition_for_notes = False
napoleon_use_admonition_for_references = False
napoleon_use_ivar = False
napoleon_use_param = True
napoleon_use_rtype = True
napoleon_preprocess_types = False
napoleon_type_aliases = None
napoleon_attr_annotations = True
napoleon_custom_sections = [
     ('形状', 'params_style'),      # 使用参数样式
    ('Performance', 'params_style')
]

# 模板路径
templates_path = ['_templates']

# 排除的文件模式
exclude_patterns = []

# 语言设置
language = 'zh_CN'

# HTML 主题
html_theme = 'sphinx_rtd_theme'  # 默认主题，也可以改为 'sphinx_rtd_theme' 等

# 主题选项
html_theme_options = {
    # 只保留 RTD 主题支持的选项
    "collapse_navigation": False,
    "sticky_navigation": True,
    "navigation_depth": 4,
    "includehidden": True,
    "titles_only": False
}

# 静态文件路径
html_static_path = ['_static']

# -- Autodoc 配置 ------------------------------------------------------------

# 自动文档的默认选项
autodoc_default_options = {
    'members': True,           # 包含所有成员
    'member-order': 'bysource',  # 按源码顺序
    'special-members': '__init__',  # 包含 __init__ 方法
    'undoc-members': True,     # 包含没有文档的成员
    'exclude-members': '__weakref__'  # 排除某些成员
}

# 自动文档的类型提示
autodoc_typehints = 'description'