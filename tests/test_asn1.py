# -*- coding: utf-8 -*-
"""
ASN.1 编解码测试用例
使用 unittest 进行自动化测试
"""

import unittest
import sys
import os

# 修复 Windows 控制台 Unicode 编码问题
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

# 添加 src 目录到路径
src_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src')
sys.path.insert(0, src_path)

from asn1_core import (
    TLV, encode_integer, encode_sequence, encode_bit_string,
    encode_octet_string, decode_ber, PERCodec, get_tag_name,
    TagNumber, decode_length
)
from teacher import Teacher, LessonPlan, InteractiveDemo
from quiz import QuizEngine, DecodingChallenge, PracticeMode, TagIdentificationQuiz
from tdd_examples import RRCExamples, SIBExamples, NASExamples


class TestBEREncoding(unittest.TestCase):
    """BER 编码测试"""
    
    def test_encode_integer_zero(self):
        """测试编码 0"""
        tlv = encode_integer(0)
        self.assertEqual(tlv.tag, TagNumber.INTEGER.value)
        self.assertEqual(tlv.to_bytes().hex().upper(), '020100')
    
    def test_encode_integer_small(self):
        """测试编码小整数"""
        tlv = encode_integer(42)
        self.assertEqual(tlv.tag, TagNumber.INTEGER.value)
        self.assertEqual(tlv.to_bytes().hex().upper(), '02012A')
    
    def test_encode_integer_127(self):
        """测试编码 127（短形式最大）"""
        tlv = encode_integer(127)
        self.assertEqual(tlv.to_bytes().hex().upper(), '02017F')
    
    def test_encode_integer_128(self):
        """测试编码 128（需要 2 字节值）"""
        tlv = encode_integer(128)
        # Tag=02, Length=02, Value=0080
        self.assertEqual(tlv.to_bytes().hex().upper(), '02020080')
    
    def test_encode_integer_large(self):
        """测试编码大整数"""
        tlv = encode_integer(10000)
        # 10000 = 0x2710, needs 2 bytes
        self.assertEqual(tlv.to_bytes().hex().upper(), '02022710')
    
    def test_encode_sequence(self):
        """测试编码 SEQUENCE"""
        elem1 = encode_integer(10)
        elem2 = encode_integer(20)
        seq = encode_sequence([elem1, elem2])
        
        self.assertEqual(seq.tag, TagNumber.SEQUENCE.value)
        # SEQUENCE tag = 0x30
        self.assertEqual(seq.to_bytes()[0], 0x30)
    
    def test_decode_ber(self):
        """测试 BER 解码"""
        # 编码两个整数
        elem1 = encode_integer(42)
        elem2 = encode_integer(100)
        data = elem1.to_bytes() + elem2.to_bytes()
        
        decoded = decode_ber(data)
        self.assertEqual(len(decoded), 2)
        self.assertEqual(decoded[0].value, b'\x2A')
        self.assertEqual(decoded[1].value, b'\x64')


class TestPEREncoding(unittest.TestCase):
    """PER 编码测试"""
    
    def setUp(self):
        self.codec = PERCodec()
    
    def test_encode_per_range_256(self):
        """测试 PER 编码（范围 0-255）"""
        bits = self.codec.encode_integer_per(42, 0, 255)
        # 范围 256 需要 8 bits
        self.assertEqual(len(bits), 8)
        self.assertEqual(bits, '00101010')  # 42 in binary
    
    def test_encode_per_range_100(self):
        """测试 PER 编码（范围 0-100）"""
        bits = self.codec.encode_integer_per(50, 0, 100)
        # 范围 101 需要 7 bits (2^7 = 128)
        self.assertEqual(len(bits), 7)
    
    def test_encode_per_range_8(self):
        """测试 PER 编码（范围 0-7）"""
        bits = self.codec.encode_integer_per(3, 0, 7)
        # 范围 8 需要 3 bits
        self.assertEqual(len(bits), 3)
        self.assertEqual(bits, '011')
    
    def test_decode_per(self):
        """测试 PER 解码"""
        bits = '00101010'
        value = self.codec.decode_integer_per(bits, 0, 255)
        self.assertEqual(value, 42)
    
    def test_bits_to_hex(self):
        """测试比特转十六进制"""
        bits = '10101010'
        hex_str = self.codec.bits_to_hex(bits)
        self.assertEqual(hex_str, 'AA')
    
    def test_per_efficiency(self):
        """测试 PER 比 BER 更紧凑"""
        value = 42
        min_val, max_val = 0, 255
        
        # BER 编码
        ber_tlv = encode_integer(value)
        ber_bits = len(ber_tlv.to_bytes()) * 8
        
        # PER 编码
        per_bits = len(self.codec.encode_integer_per(value, min_val, max_val))
        
        # PER 应该更短
        self.assertLess(per_bits, ber_bits)


class TestTLV(unittest.TestCase):
    """TLV 结构测试"""
    
    def test_tlv_to_bytes(self):
        """测试 TLV 转字节"""
        tlv = TLV(tag=0x02, length=1, value=b'\x2A')
        self.assertEqual(tlv.to_bytes(), b'\x02\x01\x2A')
    
    def test_tlv_binary_string(self):
        """测试 TLV 转二进制字符串"""
        tlv = TLV(tag=0x02, length=1, value=b'\x2A')
        binary = tlv.to_binary_string()
        self.assertEqual(binary, '00000010 00000001 00101010')
    
    def test_tlv_explain(self):
        """测试 TLV 解释"""
        tlv = TLV(tag=0x02, length=1, value=b'\x2A')
        explanation = tlv.explain()
        self.assertIn('INTEGER', explanation)
        self.assertIn('02', explanation)


class TestGetTagName(unittest.TestCase):
    """标签名称测试"""
    
    def test_integer_tag(self):
        self.assertIn('INTEGER', get_tag_name(0x02))
    
    def test_sequence_tag(self):
        self.assertIn('SEQUENCE', get_tag_name(0x30))
    
    def test_bit_string_tag(self):
        self.assertIn('BIT STRING', get_tag_name(0x03))
    
    def test_octet_string_tag(self):
        self.assertIn('OCTET STRING', get_tag_name(0x04))


class TestTeacher(unittest.TestCase):
    """教学模块测试"""
    
    def setUp(self):
        self.teacher = Teacher()
    
    def test_explain_ber_encoding(self):
        """测试 BER 编码解释"""
        explanation = self.teacher.explain_ber_encoding(42)
        self.assertIn('42', explanation)
        self.assertIn('Tag', explanation)
        self.assertIn('Length', explanation)
    
    def test_compare_ber_per(self):
        """测试 BER vs PER 对比"""
        comparison = self.teacher.compare_ber_per(42, 0, 255)
        self.assertIn('BER', comparison)
        self.assertIn('PER', comparison)
    
    def test_list_lessons(self):
        """测试课程列表"""
        lessons = LessonPlan.list_lessons()
        self.assertEqual(len(lessons), 6)
        self.assertEqual(lessons[0]['id'], 1)
    
    def test_get_lesson(self):
        """测试获取课程"""
        lesson = LessonPlan.get_lesson(1)
        self.assertIsNotNone(lesson)
        self.assertEqual(lesson['title'], 'ASN.1 基础概念')


class TestQuiz(unittest.TestCase):
    """测验模块测试"""
    
    def test_ber_encoding_quiz(self):
        """测试 BER 编码题目"""
        from quiz import BEREncodingQuiz
        quiz = BEREncodingQuiz(42)
        self.assertIn('42', quiz.question)
        self.assertEqual(quiz.answer, '02012A')
    
    def test_per_encoding_quiz(self):
        """测试 PER 编码题目"""
        from quiz import PEREncodingQuiz
        quiz = PEREncodingQuiz(42, 0, 255)
        self.assertEqual(quiz.answer, '00101010')
    
    def test_tag_identification_quiz(self):
        """测试标签识别题目"""
        quiz = TagIdentificationQuiz()
        self.assertIn('Tag', quiz.question)
        self.assertIn('0x', quiz.question)
    
    def test_quiz_engine(self):
        """测试测验引擎"""
        engine = QuizEngine()
        question = engine.generate_quiz('easy')
        self.assertIsNotNone(question)
        self.assertIsNotNone(question.question)
        self.assertIsNotNone(question.answer)
    
    def test_decoding_challenge(self):
        """测试解码挑战"""
        challenge = DecodingChallenge.generate_challenge('easy')
        self.assertIn('encoded_hex', challenge)
        self.assertIn('answer', challenge)
        self.assertIn('hint', challenge)


class Test3GPPExamples(unittest.TestCase):
    """3GPP 协议实例测试"""
    
    def test_rrc_connection_request(self):
        """测试 RRC Connection Request"""
        example = RRCExamples.rrc_connection_request()
        self.assertEqual(example['name'], 'RRC Connection Request')
        self.assertEqual(example['direction'], 'UL (Uplink)')
        self.assertIn('ue-Identity', example['fields'])
        self.assertIn('establishmentCause', example['fields'])
    
    def test_rrc_connection_setup(self):
        """测试 RRC Connection Setup"""
        example = RRCExamples.rrc_connection_setup()
        self.assertEqual(example['name'], 'RRC Connection Setup')
        self.assertEqual(example['direction'], 'DL (Downlink)')
    
    def test_sib1(self):
        """测试 SIB1"""
        example = SIBExamples.sib1()
        self.assertIn('SIB1', example['name'])
        self.assertEqual(example['periodicity'], '80 ms')
    
    def test_sib2(self):
        """测试 SIB2"""
        example = SIBExamples.sib2()
        self.assertEqual(example['name'], 'SIB2')
        self.assertIn('radioResourceConfigCommon', example['fields'])
    
    def test_nas_attach_request(self):
        """测试 NAS Attach Request"""
        example = NASExamples.attach_request()
        self.assertEqual(example['name'], 'Attach Request')
        self.assertEqual(example['layer'], 'NAS (Non-Access Stratum)')
    
    def test_nas_attach_accept(self):
        """测试 NAS Attach Accept"""
        example = NASExamples.attach_accept()
        self.assertEqual(example['name'], 'Attach Accept')


class TestPracticeMode(unittest.TestCase):
    """练习模式测试"""
    
    def test_list_modes(self):
        """测试列出练习模式"""
        modes = PracticeMode.list_modes()
        self.assertIn('ber', modes)
        self.assertIn('per', modes)
        self.assertIn('decode', modes)
    
    def test_ber_practice(self):
        """测试 BER 练习（仅验证不报错）"""
        # 这个函数会打印输出，我们只验证它不抛异常
        try:
            PracticeMode.ber_practice()
        except Exception as e:
            self.fail(f"ber_practice raised {e}")
    
    def test_per_practice(self):
        """测试 PER 练习"""
        try:
            PracticeMode.per_practice()
        except Exception as e:
            self.fail(f"per_practice raised {e}")


class TestInteractiveDemo(unittest.TestCase):
    """互动演示测试"""
    
    def test_visualize_encoding(self):
        """测试编码可视化"""
        output = InteractiveDemo.visualize_encoding(42)
        self.assertIn('BER', output)
        self.assertIn('TAG', output)
        self.assertIn('LENGTH', output)
        self.assertIn('VALUE', output)
    
    def test_bit_level_view(self):
        """测试比特级视图"""
        data = b'\x02\x01\x2A'
        output = InteractiveDemo.bit_level_view(data)
        self.assertIn('Byte 0', output)
        self.assertIn('Byte 1', output)
        self.assertIn('Byte 2', output)


if __name__ == '__main__':
    print("=" * 60)
    print("🧪 ASN.1 编解码测试套件")
    print("=" * 60)
    print()
    
    # 运行测试
    unittest.main(verbosity=2)
