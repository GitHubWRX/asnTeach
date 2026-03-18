#!/bin/bash
# ============================================================
# 提交前检查脚本（本地 CI）- Linux/Mac 版本
# 在 commit 之前运行，确保代码能通过 GitHub CI
# ============================================================

echo "========================================"
echo "🔍 ASN.1 教学工具 - 提交前检查"
echo "========================================"
echo ""

ERROR_COUNT=0

# 检查 1: Python 版本
echo "① 检查 Python 版本..."
python --version

# 检查 2: 运行单元测试
echo ""
echo "② 运行单元测试..."
if python -m unittest tests.test_asn1 -v; then
    echo "   ✅ 测试通过"
else
    echo "   ❌ 测试失败"
    ERROR_COUNT=$((ERROR_COUNT + 1))
fi

# 检查 3: 运行示例代码
echo ""
echo "③ 运行示例代码..."
for example in examples/basic_encode.py examples/3gpp_demo.py examples/quiz_demo.py; do
    echo "   运行 $example..."
    if ! python $example; then
        echo "   ❌ $example 失败"
        ERROR_COUNT=$((ERROR_COUNT + 1))
    fi
done

# 检查 4: 验证主程序
echo ""
echo "④ 验证主程序..."
if python main.py --demo; then
    echo "   ✅ 主程序正常"
else
    echo "   ❌ 主程序执行失败"
    ERROR_COUNT=$((ERROR_COUNT + 1))
fi

# 检查 5: 代码风格检查
echo ""
echo "⑤ 检查代码风格..."
if command -v flake8 &> /dev/null; then
    echo "   已安装 flake8，运行检查..."
    if flake8 src/ tests/ --max-line-length=100 --ignore=E501,W503; then
        echo "   ✅ 代码风格检查通过"
    else
        echo "   ⚠️  发现代码风格问题（警告，不阻止提交）"
    fi
else
    echo "   ⚠️  flake8 未安装，跳过风格检查"
    echo "   提示：pip install flake8"
fi

# 总结
echo ""
echo "========================================"

if [ $ERROR_COUNT -eq 0 ]; then
    echo "✅ 所有检查通过！可以安全提交代码"
    echo ""
    echo "继续提交命令:"
    echo "  git add ."
    echo "  git commit -m '你的提交信息'"
    exit 0
else
    echo "❌ 发现 $ERROR_COUNT 个错误，请修复后再提交"
    echo ""
    echo "建议:"
    echo "  1. 查看上面的错误信息"
    echo "  2. 修复问题"
    echo "  3. 重新运行此脚本检查"
    exit 1
fi
