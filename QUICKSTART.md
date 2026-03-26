## 🎯 立即使用

### 方法一：使用快速启动脚本（推荐）

```bash
cd OneScience-Online-Document
./generate_docs.sh
```

这个脚本会自动：
1. 检查并安装 Sphinx（如果需要）
2. 生成 HTML 文档
3. 尝试在浏览器中打开

### 方法二：手动执行

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 生成文档
cd docs
make html

# 3. 查看文档
open build/html/index.html  # Mac
xdg-open build/html/index.html  # Linux
start build/html/index.html  # Windows
```

## 📚 项目包含什么？

### ✅ 源代码示例（src/）
- 
- 

### ✅ 完整的 Sphinx 配置（docs/）
- `conf.py` - 已配置好的 Sphinx 设置
- `index.rst` - 主文档页面
- 自动生成的模块文档

### ✅ 两种注释风格示例

**reStructuredText 风格：**
```python
def add(a, b):
    """
    计算两个数的和
    
    :param a: 第一个数字
    :type a: int
    :return: 两数之和
    :rtype: int
    """
    return a + b
```

**Google 风格：**
```python
def subtract(a, b):
    """计算两个数的差
    
    Args:
        a (int): 被减数
        b (int): 减数
    
    Returns:
        int: 两数之差
    """
    return a - b
```

## 🔧 如何添加自己的模块？

### 步骤 1：在 src/ 下创建你的 Python 文件

```python
# src/my_module.py
"""我的模块说明"""

def my_function(x):
    """
    函数说明
    
    :param x: 参数说明
    :return: 返回值说明
    """
    return x * 2
```

### 步骤 2：创建对应的 .rst 文档

```bash
cd docs/source
```

创建 `my_module.rst`：
```rst
my_module 模块
==============

.. automodule:: my_module
   :members:
   :undoc-members:
   :show-inheritance:
```

### 步骤 3：添加到模块列表

编辑 `docs/source/modules.rst`，添加：
```rst
模块列表
========

.. toctree::
   :maxdepth: 4

   calculator
   string_utils
   my_module        <-- 添加这行
```

### 步骤 4：重新生成文档

```bash
cd docs
make html
```

## 💡 常用技巧

### 实时预览（推荐）

```bash
pip install sphinx-autobuild
cd docs
sphinx-autobuild source build/html
```

访问 http://127.0.0.1:8000，修改代码后自动刷新！

### 清理生成的文档

```bash
cd docs
make clean
```

### 更换主题

编辑 `docs/source/conf.py`：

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

### 生成 PDF

```bash
# 需要安装 LaTeX
cd docs
make latexpdf
```

## ❓ 常见问题

### Q: 文档是空的/没有内容？
**A:** 检查以下几点：
1. 确保使用的是 docstring（三引号），不是 # 注释
2. 检查 `conf.py` 中的路径配置
3. 确保模块可以正常导入：`python -c "import your module"`

### Q: 导入模块失败？
**A:** 在 `conf.py` 中添加需要导入模块的路径：
```python
sys.path.insert(0, os.path.abspath('../../src'))
```

### Q: 缺少第三方库？
**A:** 在 `conf.py` 中 mock 导入：
```python
autodoc_mock_imports = ['numpy', 'pandas', 'tensorflow']
```

### Q: 中文显示乱码？
**A:** 在 `conf.py` 中设置：
```python
language = 'zh_CN'
```

## 📖 学习资源

- [Sphinx 官方文档](https://www.sphinx-doc.org)
- [reStructuredText 语法](https://www.sphinx-doc.org/en/master/usage/restructuredtext/basics.html)
- [autodoc 扩展](https://www.sphinx-doc.org/en/master/usage/extensions/autodoc.html)

