# 开发者指南

## 代码结构

### src/asn1_core.py

核心编解码模块，包含：

- `TLV` - Tag-Length-Value 数据结构
- `TagClass` - 标签类别枚举
- `TagNumber` - 标签号枚举
- `PERCodec` - PER 编解码器
- `encode_integer()` - 整数 BER 编码
- `encode_sequence()` - SEQUENCE 编码
- `decode_ber()` - BER 解码
- `get_tag_name()` - 获取标签名称

### src/teacher.py

教学模块，包含：

- `LessonPlan` - 课程计划
- `Teacher` - 教学助手
- `InteractiveDemo` - 互动演示

### src/quiz.py

测验模块，包含：

- `QuizQuestion` - 测验题目基类
- `BEREncodingQuiz` - BER 编码练习
- `PEREncodingQuiz` - PER 编码练习
- `TagIdentificationQuiz` - 标签识别练习
- `QuizEngine` - 测验引擎
- `DecodingChallenge` - 解码挑战
- `PracticeMode` - 练习模式

### src/tdd_examples.py

3GPP 协议实例，包含：

- `RRCExamples` - RRC 消息示例
- `SIBExamples` - SIB 消息示例
- `NASExamples` - NAS 消息示例

## 添加新功能

### 1. 添加新的编码类型

在 `asn1_core.py` 中添加编码函数：

```python
def encode_boolean(value: bool) -> TLV:
    """编码 BOOLEAN 类型"""
    value_byte = b'\xFF' if value else b'\x00'
    return TLV(tag=TagNumber.BOOLEAN.value, length=1, value=value_byte)
```

### 2. 添加新的测验题目

在 `quiz.py` 中添加题目类：

```python
class NewQuiz(QuizQuestion):
    def __init__(self):
        question = "你的问题"
        answer = "正确答案"
        explanation = "解析"
        super().__init__(question, answer, explanation)
```

### 3. 添加 3GPP 协议实例

在 `tdd_examples.py` 中添加示例：

```python
class NewExamples:
    @staticmethod
    def new_message() -> dict:
        return {
            "name": "消息名称",
            "description": "描述",
            "fields": {...},
        }
```

## 测试规范

- 所有新功能必须添加对应的测试用例
- 测试覆盖率应保持在 90% 以上
- 使用 `python tests/test_asn1.py -v` 运行测试

## 代码风格

- 遵循 PEP 8 规范
- 使用 4 空格缩进
- 函数和类添加文档字符串
- 类型注解（Python 3.7+）

## 提交规范

```
feat: 新功能
fix: 修复 bug
docs: 文档更新
style: 代码格式
refactor: 重构
test: 测试相关
chore: 构建/工具
```
