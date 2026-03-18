# -*- coding: utf-8 -*-
"""
ASN.1 编解码教学小程序 - 主程序入口
以 3GPP 空口协议为例的交互式学习工具
"""

import sys
import os

# 修复 Windows 控制台 Unicode 编码问题
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

# 添加 src 目录到路径
src_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src')
sys.path.insert(0, src_path)

from asn1_core import (
    TLV, encode_integer, encode_sequence, encode_bit_string, 
    encode_octet_string, decode_ber, PERCodec, visual_compare_ber_per,
    get_tag_name
)
from teacher import Teacher, LessonPlan, InteractiveDemo
from quiz import QuizEngine, DecodingChallenge, PracticeMode
from tdd_examples import RRCExamples, SIBExamples, NASExamples


class ASN1TeachApp:
    """
    主应用程序
    """
    
    def __init__(self):
        self.teacher = Teacher()
        self.quiz_engine = QuizEngine()
        self.per_codec = PERCodec()
    
    def show_menu(self):
        """显示主菜单"""
        print("\n" + "=" * 60)
        print("📡 ASN.1 编解码教学小程序 - 3GPP 空口协议版")
        print("=" * 60)
        print("""
  1. 📚 课程学习
  2. 🔬 编码演示
  3. 📊 BER vs PER 对比
  4. 📡 3GPP 协议实例
  5. ✏️ 互动练习
  6. 📝 测验挑战
  7. ℹ️  关于
  
  输入数字选择功能，或输入 'q' 退出
        """)
    
    def run_course(self):
        """运行课程学习"""
        print("\n📚 课程列表")
        print("-" * 60)
        
        lessons = LessonPlan.list_lessons()
        for lesson in lessons:
            print(f"  {lesson['id']}. {lesson['title']} ({lesson['duration']})")
            for topic in lesson['topics'][:2]:
                print(f"     • {topic}")
        
        try:
            choice = input("\n选择课程编号 (1-6): ").strip()
            lesson_id = int(choice)
            lesson = LessonPlan.get_lesson(lesson_id)
            
            if lesson:
                print(f"\n📖 {lesson['title']}")
                print("-" * 60)
                print(" topics:")
                for topic in lesson['topics']:
                    print(f"  • {topic}")
                print(f"\n预计时长：{lesson['duration']}")
                print("\n💡 提示：详细内容请参考 teacher.py 模块")
        except (ValueError, IndexError):
            print("无效选择")
    
    def run_encoding_demo(self):
        """运行编码演示"""
        print("\n🔬 编码演示")
        print("-" * 60)
        
        try:
            value = int(input("输入要编码的整数 (0-10000): ").strip())
            
            # BER 编码
            tlv = encode_integer(value)
            print(f"\n📘 BER 编码结果:")
            print(f"   十六进制：{tlv.to_bytes().hex().upper()}")
            print(f"   二进制：{tlv.to_binary_string()}")
            
            # 详细解释
            print("\n" + self.teacher.explain_ber_encoding(value))
            
            # 可视化
            print(InteractiveDemo.visualize_encoding(value))
            
        except ValueError:
            print("请输入有效整数")
    
    def run_ber_per_compare(self):
        """运行 BER vs PER 对比"""
        print("\n📊 BER vs PER 对比")
        print("-" * 60)
        
        try:
            value = int(input("输入整数值：").strip())
            min_val = int(input("输入最小值 (范围): ").strip())
            max_val = int(input("输入最大值 (范围): ").strip())
            
            print("\n" + self.teacher.compare_ber_per(value, min_val, max_val))
            
        except ValueError:
            print("请输入有效整数")
    
    def run_3gpp_examples(self):
        """运行 3GPP 协议实例"""
        print("\n📡 3GPP 协议实例")
        print("-" * 60)
        print("""
  1. RRC Connection Request
  2. RRC Connection Setup
  3. SIB1 (System Information Block)
  4. SIB2
  5. NAS Attach Request
  6. NAS Attach Accept
        """)
        
        try:
            choice = input("选择消息类型 (1-6): ").strip()
            
            examples = {
                "1": ("RRC Connection Request", RRCExamples.rrc_connection_request()),
                "2": ("RRC Connection Setup", RRCExamples.rrc_connection_setup()),
                "3": ("SIB1", SIBExamples.sib1()),
                "4": ("SIB2", SIBExamples.sib2()),
                "5": ("Attach Request", NASExamples.attach_request()),
                "6": ("Attach Accept", NASExamples.attach_accept()),
            }
            
            if choice in examples:
                name, example = examples[choice]
                print(f"\n📋 {name}")
                print("=" * 60)
                print(f"描述：{example.get('description', 'N/A')}")
                
                if 'direction' in example:
                    print(f"方向：{example['direction']}")
                if 'channel' in example:
                    print(f"信道：{example['channel']}")
                if 'broadcast' in example:
                    print(f"广播：{example['broadcast']}")
                if 'periodicity' in example:
                    print(f"周期：{example['periodicity']}")
                
                if 'fields' in example:
                    print("\n字段说明:")
                    for field_name, field_info in example['fields'].items():
                        if isinstance(field_info, dict):
                            print(f"\n  {field_name}:")
                            print(f"    类型：{field_info.get('type', 'N/A')}")
                            print(f"    说明：{field_info.get('description', field_info.get('value', 'N/A'))}")
                            if 'size' in field_info:
                                print(f"    大小：{field_info['size']}")
                        else:
                            print(f"  • {field_name}: {field_info}")
                
                if 'encoding_example' in example:
                    print("\n编码示例:")
                    enc = example['encoding_example']
                    for key, val in enc.items():
                        if isinstance(val, str) and len(val) > 50:
                            print(f"  {key}: {val[:50]}...")
                        else:
                            print(f"  {key}: {val}")
            
        except Exception as e:
            print(f"错误：{e}")
    
    def run_practice(self):
        """运行互动练习"""
        print("\n✏️ 互动练习")
        print("-" * 60)
        print(PracticeMode.list_modes())
        
        try:
            choice = input("\n选择练习模式 (ber/per/decode/tag/3gpp): ").strip().lower()
            
            if choice == "ber":
                PracticeMode.ber_practice()
            elif choice == "per":
                PracticeMode.per_practice()
            elif choice == "decode":
                PracticeMode.decode_practice()
            elif choice == "tag":
                # 标签识别练习
                print("\n🏷️ 标签识别练习")
                for i in range(5):
                    from quiz import TagIdentificationQuiz
                    q = TagIdentificationQuiz()
                    print(f"\n问题：{q.question}")
                    print(f"答案：{q.answer}")
            elif choice == "3gpp":
                self.run_3gpp_examples()
            else:
                print("未知模式")
                
        except Exception as e:
            print(f"错误：{e}")
    
    def run_quiz(self):
        """运行测验"""
        print("\n📝 测验挑战")
        print("-" * 60)
        
        try:
            difficulty = input("选择难度 (easy/medium/hard): ").strip().lower()
            if difficulty not in ["easy", "medium", "hard"]:
                difficulty = "medium"
            
            num = int(input("题目数量 (1-10): ").strip() or "5")
            num = max(1, min(10, num))
            
            self.quiz_engine.run_quiz(num_questions=num, difficulty=difficulty)
            
        except Exception as e:
            print(f"错误：{e}")
    
    def show_about(self):
        """显示关于信息"""
        print("\n" + "=" * 60)
        print("关于 ASN.1 编解码教学小程序")
        print("=" * 60)
        print("""
版本：1.0.0
目标：通过 3GPP 空口协议实例学习 ASN.1 编解码

功能特性:
  • ASN.1 基础知识教学（BER/PER 编码规则）
  • 3GPP 协议实例展示（RRC、SIB、NAS 等）
  • 编解码可视化演示
  • 互动练习和测验

项目结构:
  • asn1_core.py    - ASN.1 编解码核心
  • tdd_examples.py - 3GPP 协议实例
  • teacher.py      - 教学模块
  • quiz.py         - 互动练习
  • main.py         - 主程序入口

技术栈:
  • Python 3.7+
  • 无外部依赖（纯标准库）

参考资源:
  • 3GPP TS 36.331 (RRC 协议)
  • 3GPP TS 24.301 (NAS 协议)
  • ITU-T X.690 (ASN.1 编码规则)
  • ITU-T X.691 (PER 编码规则)
        """)
    
    def run(self):
        """运行主循环"""
        print("\n👋 欢迎使用 ASN.1 编解码教学小程序！")
        
        while True:
            self.show_menu()
            
            try:
                choice = input("请选择 > ").strip().lower()
                
                if choice == 'q' or choice == 'quit' or choice == 'exit':
                    print("\n👋 再见！")
                    break
                elif choice == '1':
                    self.run_course()
                elif choice == '2':
                    self.run_encoding_demo()
                elif choice == '3':
                    self.run_ber_per_compare()
                elif choice == '4':
                    self.run_3gpp_examples()
                elif choice == '5':
                    self.run_practice()
                elif choice == '6':
                    self.run_quiz()
                elif choice == '7':
                    self.show_about()
                else:
                    print("无效选择，请重试")
            
            except KeyboardInterrupt:
                print("\n\n👋 中断退出")
                break
            except EOFError:
                print("\n\n👋 再见！")
                break


def quick_demo():
    """快速演示模式（非交互）"""
    print("=" * 60)
    print("ASN.1 编解码快速演示")
    print("=" * 60)
    
    # 演示 1: BER 编码
    print("\n1️⃣ BER 编码示例")
    value = 42
    tlv = encode_integer(value)
    print(f"   整数 {value} → BER: {tlv.to_bytes().hex().upper()}")
    
    # 演示 2: PER 编码
    print("\n2️⃣ PER 编码示例")
    per_codec = PERCodec()
    bits = per_codec.encode_integer_per(42, 0, 255)
    print(f"   整数 42 (范围 0-255) → PER: {bits}")
    print(f"   十六进制：{per_codec.bits_to_hex(bits)}")
    
    # 演示 3: BER vs PER 对比
    print("\n3️⃣ BER vs PER 对比")
    print(visual_compare_ber_per(42, 0, 255))
    
    # 演示 4: 3GPP 示例
    print("\n4️⃣ 3GPP RRC Connection Request")
    rrc = RRCExamples.rrc_connection_request()
    print(f"   消息：{rrc['name']}")
    print(f"   方向：{rrc['direction']}")
    print(f"   编码：{rrc['encoding_example']['hex']}")


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        # 快速演示模式
        quick_demo()
    else:
        # 交互模式
        try:
            app = ASN1TeachApp()
            app.run()
        except Exception as e:
            print(f"程序错误：{e}")
            import traceback
            traceback.print_exc()
