# CI 快速参考卡片

## 🚀 一句话解释 CI

**CI = 每次提交代码时，自动运行测试，确保不破坏现有功能**

## 📁 CI 文件位置

```
.github/workflows/ci.yml  ← CI 配置文件
docs/CI_GUIDE.md          ← 详细解释文档
scripts/
  ├── pre_commit_check.ps1  ← Windows 本地检查
  └── pre_commit_check.sh   ← Linux/Mac 本地检查
```

## ✅ CI 检查什么？

| 检查项 | 说明 | 失败后果 |
|--------|------|----------|
| 单元测试 | 运行 40 个测试用例 | ❌ 阻止合并 |
| 示例代码 | 验证 3 个示例可执行 | ❌ 阻止合并 |
| 主程序 | 验证 main.py 可启动 | ❌ 阻止合并 |
| 代码风格 | flake8 检查 PEP 8 | ⚠️ 仅警告 |

## 🔧 本地运行 CI（提交前）

### Windows

```powershell
.\scripts\pre_commit_check.ps1
```

### Linux/Mac

```bash
chmod +x scripts/pre_commit_check.sh
./scripts/pre_commit_check.sh
```

## 📊 查看 CI 结果

1. 打开 GitHub 仓库
2. 点击 **Actions** 标签
3. 查看最近的运行记录
   - ✅ 绿色 = 通过
   - ❌ 红色 = 失败

## 🛠️ CI 失败怎么办？

```bash
# 1. 本地运行测试查看错误
python -m unittest tests.test_asn1 -v

# 2. 修复问题

# 3. 重新提交
git add .
git commit -m "fix: 修复测试问题"
git push

# 4. CI 会自动重新运行
```

## 📝 CI 配置关键部分

```yaml
name: CI - 自动化测试

on:
  push:
    branches: [master, main, 'feat/**']
  pull_request:
    branches: [master, main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4        # 下载代码
      - uses: actions/setup-python@v5   # 安装 Python
      - run: pip install -r requirements.txt  # 安装依赖
      - run: python -m unittest tests.test_asn1 -v  # 运行测试
```

## 🎯 最佳实践

- ✅ 提交前本地运行测试
- ✅ 小步提交，频繁集成
- ✅ CI 失败立即修复
- ✅ 不在 master 直接推送（用 PR）

## 📖 详细文档

查看 [`docs/CI_GUIDE.md`](docs/CI_GUIDE.md) 了解每行代码的详细解释。

---

**CI 是你的安全网，不是负担！** 🛡️
