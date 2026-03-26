#!/bin/bash

echo "=========================================="
echo "  OneScience文档项目"
echo "=========================================="
echo ""

# 检查是否安装了 Sphinx
if ! command -v sphinx-build &> /dev/null
then
    echo "⚠️  Sphinx 未安装，正在安装..."
    pip install sphinx sphinx-rtd-theme --break-system-packages
    if [ $? -ne 0 ]; then
        echo "❌ 安装失败，请手动运行："
        echo "   pip install sphinx sphinx-rtd-theme"
        exit 1
    fi
    echo "✅ Sphinx 安装完成"
    echo ""
fi

# 进入文档目录

cd docs
sphinx-apidoc -f -o source/ ../src/

echo "📝 正在生成文档..."
make html

if [ $? -eq 0 ]; then
    echo ""
    echo "=========================================="
    echo "✅ 文档生成成功！"
    echo "=========================================="
    echo ""
    echo "📄 文档位置: docs/build/html/index.html"
    echo ""
    echo "🌐 在浏览器中打开："
    
    # 尝试自动打开浏览器
    if [[ "$OSTYPE" == "linux-gnu"* ]]; then
        xdg-open build/html/index.html 2>/dev/null || echo "   file://$(pwd)/build/html/index.html"
    elif [[ "$OSTYPE" == "darwin"* ]]; then
        open build/html/index.html || echo "   file://$(pwd)/build/html/index.html"
    else
        echo "   file://$(pwd)/build/html/index.html"
    fi
    echo ""
    echo "💡 提示："
    echo "   - 修改代码注释后重新运行此脚本即可更新文档"
    echo "   - 使用 'make clean' 清理生成的文件"
    echo "   - 使用 'sphinx-autobuild source build/html' 实时预览"
else
    echo ""
    echo "❌ 文档生成失败，请检查错误信息"
    exit 1
fi
