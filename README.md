# ASN.1 编解码教学小程序

以 3GPP 空口协议为例的交互式学习工具

## 功能特性

- 📚 ASN.1 基础知识教学（BER/PER 编码规则）
- 📡 3GPP 协议实例（SIB1、RRC Connection Request 等）
- 🔍 编解码可视化演示
- ✏️ 互动练习模式
- 🌐 Web 图形界面（Flask）
- 🧪 自动化测试（40+ 测试用例）

## 快速开始

### 命令行模式

```bash
# 交互模式
python main.py

# 快速演示模式
python main.py --demo
```

### Web 界面模式

```bash
# 安装依赖
pip install flask

# 启动 Web 服务
python web_app.py

# 访问 http://localhost:5000
```

### 运行测试

```bash
# 运行自动化测试
python test_asn1.py

# 查看测试覆盖率
python -m unittest discover -v
```

## 项目结构

```
asnTeach/
├── main.py           # 命令行主程序
├── web_app.py        # Web 界面（Flask）
├── asn1_core.py      # ASN.1 编解码核心（BER/PER）
├── tdd_examples.py   # 3GPP 协议实例
├── teacher.py        # 教学模块
├── quiz.py           # 互动练习和测验
├── test_asn1.py      # 自动化测试（40+ 用例）
├── requirements.txt  # 依赖
├── .gitignore        # Git 忽略规则
└── README.md         # 说明文档
```

## 测试覆盖

- ✅ BER 编码测试（7 个用例）
- ✅ PER 编码测试（6 个用例）
- ✅ TLV 结构测试（3 个用例）
- ✅ 标签识别测试（4 个用例）
- ✅ 教学模块测试（4 个用例）
- ✅ 测验模块测试（5 个用例）
- ✅ 3GPP 实例测试（6 个用例）
- ✅ 练习模式测试（3 个用例）
- ✅ 互动演示测试（2 个用例）

共 **40 个测试用例**，全部通过 ✅

## 持续集成 (CI)

本项目配置了 GitHub Actions CI，每次提交自动运行测试。

### CI 检查项

- ✅ 运行 40 个单元测试
- ✅ 验证示例代码可执行
- ✅ 验证主程序可启动
- ✅ 代码风格检查（flake8）

### 本地运行 CI 检查

提交前可在本地运行检查：

```bash
# Windows PowerShell
.\scripts\pre_commit_check.ps1

# Linux/Mac
chmod +x scripts/pre_commit_check.sh
./scripts/pre_commit_check.sh
```

详见 [CI 配置指南](docs/CI_GUIDE.md)

## 接口限制

本程序为本地教学工具，无外部 API 调用限制。
