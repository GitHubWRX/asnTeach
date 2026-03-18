# ASN.1 编解码教学工具 - 用户指南

## 快速开始

### 安装依赖

```bash
pip install -r requirements.txt
```

### 运行方式

#### 1. 命令行交互模式

```bash
python main.py
```

#### 2. 快速演示模式

```bash
python main.py --demo
```

#### 3. Web 图形界面

```bash
python src/web_app.py
# 访问 http://localhost:5000
```

#### 4. 运行测试

```bash
python tests/test_asn1.py
```

## 项目结构

```
asnTeach/
├── main.py              # 命令行主程序入口
├── requirements.txt     # Python 依赖
├── README.md           # 项目说明
├── .gitignore          # Git 忽略规则
│
├── src/                # 源代码目录
│   ├── __init__.py     # 包初始化
│   ├── asn1_core.py    # ASN.1 编解码核心
│   ├── teacher.py      # 教学模块
│   ├── quiz.py         # 测验和练习
│   ├── tdd_examples.py # 3GPP 协议实例
│   └── web_app.py      # Web 界面
│
├── tests/              # 测试目录
│   └── test_asn1.py    # 自动化测试（40+ 用例）
│
├── examples/           # 示例代码
│   ├── basic_encode.py # 基础编码示例
│   ├── 3gpp_demo.py    # 3GPP 协议演示
│   └── quiz_demo.py    # 测验演示
│
├── docs/               # 文档目录
│   └── USER_GUIDE.md   # 用户指南
│
└── assets/             # 资源文件（图片、样式等）
```

## 功能说明

### 1. BER 编码演示

BER（Basic Encoding Rules）是 ASN.1 的基本编码规则，采用 TLV（Tag-Length-Value）结构。

**示例：**
```python
from asn1_core import encode_integer

tlv = encode_integer(42)
print(tlv.to_bytes().hex().upper())  # 输出：02012A
```

### 2. PER 编码演示

PER（Packed Encoding Rules）是更紧凑的编码规则，适合无线传输。

**示例：**
```python
from asn1_core import PERCodec

codec = PERCodec()
bits = codec.encode_integer_per(42, 0, 255)
print(bits)  # 输出：00101010
```

### 3. 3GPP 协议实例

包含 RRC、SIB、NAS 等空口消息的 ASN.1 编码示例。

**示例：**
```python
from tdd_examples import RRCExamples

rrc = RRCExamples.rrc_connection_request()
print(rrc['name'])         # RRC Connection Request
print(rrc['direction'])    # UL (Uplink)
```

### 4. 测验和练习

提供多种难度的测验题目，帮助巩固学习效果。

**示例：**
```python
from quiz import QuizEngine

engine = QuizEngine()
result = engine.run_quiz(num_questions=5, difficulty="medium")
print(result['score'])  # 输出：5/5
```

## 常见问题

### Q: 为什么 Windows 控制台显示乱码？

A: 程序已自动处理 UTF-8 编码，如果仍有问题，请确保：
1. 使用 Python 3.7+
2. 控制台字体支持中文

### Q: Web 界面无法启动？

A: 检查是否安装了 Flask：
```bash
pip install flask
```

### Q: 如何运行测试？

A: 在项目根目录运行：
```bash
python tests/test_asn1.py
```

## 学习资源

- 3GPP TS 36.331 (RRC 协议)
- 3GPP TS 24.301 (NAS 协议)
- ITU-T X.690 (ASN.1 编码规则)
- ITU-T X.691 (PER 编码规则)
