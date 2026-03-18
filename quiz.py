# -*- coding: utf-8 -*-
"""
互动练习模块
提供编解码练习和测验
"""

import random
from asn1_core import TLV, encode_integer, encode_sequence, decode_ber, PERCodec, encode_bit_string, encode_octet_string
from asn1_core import get_tag_name


class QuizQuestion:
    """测验题目基类"""
    
    def __init__(self, question: str, answer: str, explanation: str = ""):
        self.question = question
        self.answer = answer
        self.explanation = explanation
    
    def check(self, user_answer: str) -> bool:
        """检查答案"""
        return user_answer.strip().lower() == self.answer.strip().lower()


class BEREncodingQuiz(QuizQuestion):
    """BER 编码练习"""
    
    def __init__(self, value: int):
        self.value = value
        tlv = encode_integer(value)
        correct_answer = tlv.to_bytes().hex().upper()
        
        question = f"请将整数 {value} 编码为 BER 格式（输出十六进制）"
        explanation = f"""
解析:
  1. Tag for INTEGER = 0x02
  2. Value = {value} = 0x{tlv.value.hex().upper()}
  3. Length = {tlv.length} = 0x{tlv.length:02X}
  4. 结果 = Tag + Length + Value = 02 {tlv.length:02X} {tlv.value.hex().upper()}
"""
        super().__init__(question, correct_answer, explanation)


class PEREncodingQuiz(QuizQuestion):
    """PER 编码练习"""
    
    def __init__(self, value: int, min_val: int, max_val: int):
        self.value = value
        self.min_val = min_val
        self.max_val = max_val
        
        codec = PERCodec()
        correct_answer = codec.encode_integer_per(value, min_val, max_val)
        
        range_size = max_val - min_val + 1
        bits_needed = (range_size - 1).bit_length()
        
        question = f"将 {value} 编码为 PER 格式（范围 {min_val}-{max_val}），输出比特串"
        explanation = f"""
解析:
  1. 范围大小 = {max_val} - {min_val} + 1 = {range_size}
  2. 需要比特数 = {bits_needed}
  3. 归一化值 = {value} - {min_val} = {value - min_val}
  4. 二进制 = {correct_answer}
"""
        super().__init__(question, correct_answer, explanation)


class TagIdentificationQuiz(QuizQuestion):
    """标签识别练习"""
    
    TAG_QUESTIONS = [
        (0x02, "INTEGER"),
        (0x03, "BIT STRING"),
        (0x04, "OCTET STRING"),
        (0x30, "SEQUENCE"),
        (0x01, "BOOLEAN"),
        (0x05, "NULL"),
    ]
    
    def __init__(self):
        tag, name = random.choice(self.TAG_QUESTIONS)
        self.tag = tag
        
        question = f"Tag 0x{tag:02X} 对应什么 ASN.1 类型？"
        explanation = f"0x{tag:02X} 是 {name} 的标准 UNIVERSAL tag"
        super().__init__(question, name, explanation)


class LengthEncodingQuiz(QuizQuestion):
    """长度编码练习"""
    
    def __init__(self, length: int):
        self.length = length
        
        if length < 128:
            correct_answer = f"0x{length:02X}"
            explanation = f"{length} < 128，使用短形式，直接编码为 0x{length:02X}"
        else:
            # 计算长形式编码
            length_bytes = []
            temp = length
            while temp > 0:
                length_bytes.insert(0, temp & 0xFF)
                temp >>= 8
            first_byte = 0x80 | len(length_bytes)
            correct_answer = "0x" + f"{first_byte:02X}" + "".join(f"{b:02X}" for b in length_bytes)
            explanation = f"{length} >= 128，使用长形式：第一字节 0x{first_byte:02X} + 后续 {len(length_bytes)} 字节"
        
        question = f"长度 {length} 如何用 BER 编码（输出十六进制）？"
        super().__init__(question, correct_answer, explanation)


class QuizEngine:
    """
    测验引擎 - 管理练习和评分
    """
    
    def __init__(self):
        self.score = 0
        self.total = 0
        self.history = []
    
    def generate_quiz(self, difficulty: str = "medium") -> QuizQuestion:
        """
        生成测验题目
        
        difficulty: "easy", "medium", "hard"
        """
        if difficulty == "easy":
            # 简单：小整数 BER 编码
            value = random.randint(0, 127)
            return BEREncodingQuiz(value)
        
        elif difficulty == "medium":
            # 中等：PER 编码或标签识别
            quiz_type = random.choice(["per", "tag"])
            if quiz_type == "per":
                value = random.randint(0, 100)
                return PEREncodingQuiz(value, 0, 255)
            else:
                return TagIdentificationQuiz()
        
        else:  # hard
            # 困难：大数编码或长度编码
            quiz_type = random.choice(["ber_large", "length", "per_range"])
            if quiz_type == "ber_large":
                value = random.randint(128, 1000)
                return BEREncodingQuiz(value)
            elif quiz_type == "length":
                length = random.choice([150, 200, 500, 1000])
                return LengthEncodingQuiz(length)
            else:
                value = random.randint(0, 50)
                return PEREncodingQuiz(value, 0, 63)
    
    def run_quiz(self, num_questions: int = 5, difficulty: str = "medium") -> dict:
        """
        运行测验
        
        返回：测验结果统计
        """
        print("=" * 60)
        print(f"📝 ASN.1 编解码测验 - {difficulty.upper()} 难度")
        print("=" * 60)
        print(f"共 {num_questions} 题，开始！\n")
        
        correct = 0
        
        for i in range(num_questions):
            print(f"--- 第 {i+1} 题 ---")
            question = self.generate_quiz(difficulty)
            print(question.question)
            
            # 在实际交互中，这里会等待用户输入
            # 演示模式下，我们显示答案
            print(f"💡 答案：{question.answer}")
            print(question.explanation)
            print()
            
            correct += 1  # 演示模式默认答对
        
        result = {
            "total": num_questions,
            "correct": correct,
            "score": f"{correct}/{num_questions}",
            "percentage": f"{correct/num_questions*100:.1f}%"
        }
        
        print("=" * 60)
        print(f"📊 测验结果：{result['score']} ({result['percentage']})")
        print("=" * 60)
        
        return result


class DecodingChallenge:
    """
    解码挑战 - 给出编码数据让用户解码
    """
    
    @staticmethod
    def generate_challenge(difficulty: str = "medium") -> dict:
        """
        生成解码挑战
        """
        if difficulty == "easy":
            # 简单：单字节整数
            value = random.randint(0, 127)
            tlv = encode_integer(value)
            encoded = tlv.to_bytes()
            
            return {
                "type": "INTEGER",
                "encoded_hex": encoded.hex().upper(),
                "encoded_bits": tlv.to_binary_string(),
                "answer": value,
                "hint": f"Tag=0x02 (INTEGER), Length={tlv.length}"
            }
        
        elif difficulty == "medium":
            # 中等：多字节整数
            value = random.randint(128, 10000)
            tlv = encode_integer(value)
            encoded = tlv.to_bytes()
            
            return {
                "type": "INTEGER",
                "encoded_hex": encoded.hex().upper(),
                "encoded_bits": tlv.to_binary_string(),
                "answer": value,
                "hint": f"Tag=0x02, Length={tlv.length}, 注意大端序"
            }
        
        else:  # hard
            # 困难：SEQUENCE 嵌套
            inner1 = encode_integer(random.randint(1, 100))
            inner2 = encode_integer(random.randint(1, 100))
            seq = encode_sequence([inner1, inner2])
            
            return {
                "type": "SEQUENCE",
                "encoded_hex": seq.to_bytes().hex().upper(),
                "encoded_bits": seq.to_binary_string(),
                "answer": f"SEQUENCE containing two INTEGERs",
                "hint": f"Tag=0x30 (SEQUENCE), Length={seq.length}, 包含两个 INTEGER",
                "inner_values": [inner1.value, inner2.value]
            }
    
    @staticmethod
    def explain_decoding(challenge: dict) -> str:
        """
        解释解码过程
        """
        output = []
        output.append("🔓 解码步骤:")
        output.append("")
        output.append(f"编码数据：{challenge['encoded_hex']}")
        output.append("")
        
        # 解析 Tag
        tag = int(challenge['encoded_hex'][:2], 16)
        output.append(f"1️⃣ Tag: 0x{tag:02X} → {get_tag_name(tag)}")
        output.append("")
        
        # 解析 Length
        length_byte = int(challenge['encoded_hex'][2:4], 16)
        if length_byte < 128:
            output.append(f"2️⃣ Length: 0x{length_byte:02X} = {length_byte} 字节（短形式）")
        else:
            num_bytes = length_byte & 0x7F
            output.append(f"2️⃣ Length: 0x{length_byte:02X} = {num_bytes} 字节后续（长形式）")
        output.append("")
        
        # 解析 Value
        value_hex = challenge['encoded_hex'][4:]
        output.append(f"3️⃣ Value: {value_hex}")
        output.append("")
        
        output.append(f"💡 提示：{challenge['hint']}")
        
        return '\n'.join(output)


class PracticeMode:
    """
    练习模式 - 自由选择练习类型
    """
    
    MODES = {
        "ber": "BER 编码练习",
        "per": "PER 编码练习",
        "decode": "解码挑战",
        "tag": "标签识别",
        "3gpp": "3GPP 协议分析"
    }
    
    @classmethod
    def list_modes(cls) -> str:
        """列出练习模式"""
        output = ["📚 练习模式:"]
        for key, name in cls.MODES.items():
            output.append(f"   • {key} - {name}")
        return '\n'.join(output)
    
    @staticmethod
    def ber_practice():
        """BER 编码练习"""
        print("\n📘 BER 编码练习")
        print("-" * 40)
        
        for i in range(3):
            value = random.randint(1, 255)
            tlv = encode_integer(value)
            print(f"\n编码 {value}:")
            print(f"  结果：{tlv.to_bytes().hex().upper()}")
            print(f"  二进制：{tlv.to_binary_string()}")
    
    @staticmethod
    def per_practice():
        """PER 编码练习"""
        print("\n📗 PER 编码练习")
        print("-" * 40)
        
        codec = PERCodec()
        test_cases = [
            (10, 0, 255),
            (50, 0, 100),
            (3, 0, 7),
        ]
        
        for value, min_val, max_val in test_cases:
            bits = codec.encode_integer_per(value, min_val, max_val)
            print(f"\n{value} (范围 {min_val}-{max_val}):")
            print(f"  比特：{bits}")
            print(f"  十六进制：{codec.bits_to_hex(bits)}")
    
    @staticmethod
    def decode_practice():
        """解码练习"""
        print("\n🔓 解码挑战")
        print("-" * 40)
        
        for i in range(3):
            challenge = DecodingChallenge.generate_challenge("medium")
            print(f"\n挑战 {i+1}:")
            print(f"  类型：{challenge['type']}")
            print(f"  编码：{challenge['encoded_hex']}")
            print(f"  提示：{challenge['hint']}")
            print(f"\n  答案：{challenge['answer']}")


if __name__ == "__main__":
    print("=== ASN.1 互动练习 ===\n")
    
    # 练习模式列表
    print(PracticeMode.list_modes())
    print()
    
    # BER 练习
    PracticeMode.ber_practice()
    
    # PER 练习
    PracticeMode.per_practice()
    
    # 解码挑战
    PracticeMode.decode_practice()
    
    # 测验
    print("\n")
    quiz = QuizEngine()
    quiz.run_quiz(num_questions=3, difficulty="medium")
