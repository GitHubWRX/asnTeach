# ASN.1 编解码教学小程序

以 3GPP 空口协议为例的交互式学习工具

## 功能特性

- 📚 ASN.1 基础知识教学（BER/PER 编码规则）
- 📡 3GPP 协议实例（SIB1、RRC Connection Request 等）
- 🔍 编解码可视化演示
- ✏️ 互动练习模式

## 快速开始

```bash
# 运行主程序
python main.py

# 或运行 Web 界面
python web_app.py
```

## 项目结构

```
asnTeach/
├── main.py           # 命令行主程序
├── web_app.py        # Web 界面（可选）
├── asn1_core.py      # ASN.1 编解码核心
├── tdd_examples.py   # 3GPP 协议实例
├── teacher.py        # 教学模块
├── quiz.py           # 互动练习
├── requirements.txt  # 依赖
└── README.md         # 说明文档
```

## 接口限制

本程序为本地教学工具，无外部 API 调用限制。
