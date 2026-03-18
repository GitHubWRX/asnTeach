# CI（持续集成）配置指南

## 📖 什么是 CI？

**CI = Continuous Integration（持续集成）**

简单说就是：**每次提交代码时，自动运行测试，确保没有破坏现有功能。**

### 为什么需要 CI？

| 没有 CI | 有 CI |
|---------|-------|
| ❌ 手动运行测试，容易忘记 | ✅ 自动运行，不会遗漏 |
| ❌ 合并后才发现 bug | ✅ 合并前就发现问题 |
| ❌ 不同环境结果不一致 | ✅ 统一环境，结果可靠 |
| ❌ 新人不知道要测什么 | ✅ 自动化流程，清晰明确 |

### CI 工作流程

```
你提交代码 → GitHub 检测到变化 → 自动运行 CI → 测试通过 ✅ → 允许合并
                                          ↓
                                    测试失败 ❌ → 阻止合并，需要修复
```

## 🛠️ 本项目 CI 配置

### 文件位置

```
.github/workflows/ci.yml
```

### 触发条件

CI 会在以下情况自动运行：

1. **Push 到 master/main 分支**
2. **Push 到 feat/* 功能分支**
3. **创建或更新 Pull Request**

### CI 执行的任务

#### 任务 1：自动化测试（test）

| 步骤 | 操作 | 目的 |
|------|------|------|
| ① | 检出代码 | 下载最新代码到运行环境 |
| ② | 设置 Python | 安装 Python 3.10 |
| ③ | 安装依赖 | 安装 requirements.txt 中的包 |
| ④ | 运行测试 | 执行 40 个单元测试 |
| ⑤ | 运行示例 | 验证示例代码可执行 |
| ⑥ | 验证主程序 | 确保主程序能正常启动 |

#### 任务 2：代码质量检查（lint）

| 步骤 | 操作 | 目的 |
|------|------|------|
| ① | 检出代码 | 下载最新代码 |
| ② | 设置 Python | 安装 Python 3.10 |
| ③ | 安装 flake8 | 代码风格检查工具 |
| ④ | 检查风格 | 确保符合 PEP 8 规范 |

## 📊 查看 CI 结果

### 在 GitHub 上

1. 打开你的仓库页面
2. 点击 **"Actions"** 标签
3. 看到最近的运行记录：
   - ✅ 绿色 = 通过
   - ❌ 红色 = 失败
   - 🟡 黄色 = 运行中

### CI 失败时怎么办？

1. 点击失败的运行记录
2. 查看具体哪个步骤失败了
3. 阅读错误信息
4. 本地修复后重新提交

```bash
# 本地运行测试（和 CI 一样）
python -m unittest tests.test_asn1 -v

# 本地检查代码风格
flake8 src/ tests/ --max-line-length=100 --ignore=E501,W503
```

## 🔧 自定义 CI

### 添加新的 Python 版本测试

编辑 `.github/workflows/ci.yml`：

```yaml
strategy:
  matrix:
    python-version: ["3.8", "3.9", "3.10", "3.11"]  # 添加更多版本
```

### 添加新的测试命令

在 `steps` 中添加：

```yaml
- name: 运行集成测试
  run: |
    python tests/test_integration.py
```

### 只在特定条件下运行

```yaml
on:
  push:
    branches:
      - master
    paths:
      - 'src/**'      # 只当 src/ 目录变化时
      - 'tests/**'    # 或 tests/ 目录变化时
```

### 添加通知

```yaml
- name: 发送通知
  if: failure()  # 只在失败时运行
  run: |
    # 可以集成钉钉、企业微信、Slack 等
    curl -X POST "通知 webhook URL"
```

## 📝 最佳实践

### ✅ 推荐做法

1. **保持测试快速** - CI 应在 5 分钟内完成
2. **测试覆盖核心功能** - 关键代码必须有测试
3. **失败立即修复** - 不要忽略失败的 CI
4. **本地先测试** - 提交前本地运行测试

### ❌ 避免的做法

1. ~~在 CI 中运行交互式命令~~
2. ~~依赖本地环境配置~~
3. ~~跳过失败的测试~~
4. ~~在 master 分支直接推送（应使用 PR）~~

## 🚀 启用 GitHub Actions

### 步骤 1：推送到 GitHub

```bash
# 添加远程仓库（替换为你的仓库地址）
git remote add origin https://github.com/你的用户名/asnTeach.git

# 推送代码
git push -u origin master
```

### 步骤 2：在 GitHub 上查看

1. 打开 https://github.com/你的用户名/asnTeach
2. 点击 **Actions** 标签
3. 第一次会自动运行 CI

### 步骤 3：配置分支保护（推荐）

1. 仓库 → Settings → Branches
2. Add branch protection rule
3. Branch name: `master`
4. 勾选 **Require status checks to pass before merging**
5. 选择 `CI - 自动化测试` 和 `代码质量检查`
6. 保存

现在，所有 PR 必须通过 CI 才能合并！

## 📈 CI 状态徽章

可以在 README.md 中添加状态徽章：

```markdown
[![CI](https://github.com/你的用户名/asnTeach/actions/workflows/ci.yml/badge.svg)](https://github.com/你的用户名/asnTeach/actions/workflows/ci.yml)
```

显示效果：![CI](https://img.shields.io/badge/CI-passing-brightgreen)

## 🆘 常见问题

### Q: CI 运行太慢怎么办？

A: 优化建议：
- 减少测试数量或使用并行测试
- 使用缓存（`actions/cache`）
- 只运行变化的测试

### Q: 如何跳过 CI？

A: 在 commit message 中添加 `[skip ci]`：
```bash
git commit -m "docs: 更新 README [skip ci]"
```

### Q: CI 失败但本地测试通过？

A: 可能原因：
- 环境差异（使用相同 Python 版本）
- 依赖版本不同（锁定依赖版本）
- 路径问题（使用相对路径）

### Q: 如何调试 CI？

A: 在 workflow 中添加调试步骤：
```yaml
- name: 调试信息
  run: |
    echo "Python 版本：$(python --version)"
    echo "当前目录：$(pwd)"
    echo "文件列表：$(ls -la)"
```

## 📚 相关资源

- [GitHub Actions 官方文档](https://docs.github.com/en/actions)
- [Python Actions 模板](https://github.com/actions/starter-workflows/tree/main/ci)
- [flake8 文档](https://flake8.pycqa.org/)

---

**记住：CI 是你的安全网，不是负担！** 🛡️
