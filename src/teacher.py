# -*- coding: utf-8 -*-
"""
ASN.1 教学模块
提供渐进式学习路径和详细解释
"""

from asn1_core import TLV, encode_integer, encode_sequence, decode_ber, PERCodec, visual_compare_ber_per
from asn1_core import get_tag_name, encode_bit_string, encode_octet_string


class LessonPlan:
    """
    教学计划 - 渐进式学习路径
    """
    
    LESSONS = [
        {
            "id": 1,
            "title": "ASN.1 基础概念",
            "duration": "10 分钟",
            "topics": [
                "什么是 ASN.1？",
                "为什么需要 ASN.1？",
                "ASN.1 的应用场景（3GPP、SNMP、X.509 等）"
            ]
        },
        {
            "id": 2,
            "title": "TLV 编码原理",
            "duration": "15 分钟",
            "topics": [
                "Tag-Length-Value 结构",
                "BER 编码规则",
                "长度字段的短形式和长形式"
            ]
        },
        {
            "id": 3,
            "title": "ASN.1 数据类型",
            "duration": "20 分钟",
            "topics": [
                "基本类型：INTEGER, BOOLEAN, BIT STRING, OCTET STRING",
                "构造类型：SEQUENCE, SET",
                "字符串类型：PrintableString, UTF8String"
            ]
        },
        {
            "id": 4,
            "title": "PER 编码详解",
            "duration": "20 分钟",
            "topics": [
                "PER vs BER：为什么 PER 更紧凑？",
                "对齐 PER vs 非对齐 PER",
                "范围约束的作用"
            ]
        },
        {
            "id": 5,
            "title": "3GPP 协议实战",
            "duration": "30 分钟",
            "topics": [
                "RRC 消息结构",
                "SIB 广播信息",
                "NAS 信令消息"
            ]
        },
        {
            "id": 6,
            "title": "动手实践",
            "duration": "30 分钟",
            "topics": [
                "编码练习",
                "解码挑战",
                "真实消息分析"
            ]
        }
    ]
    
    @classmethod
    def get_lesson(cls, lesson_id: int) -> dict:
        """获取指定课程"""
        for lesson in cls.LESSONS:
            if lesson["id"] == lesson_id:
                return lesson
        return None
    
    @classmethod
    def list_lessons(cls) -> list:
        """列出所有课程"""
        return cls.LESSONS


class Teacher:
    """
    教学助手 - 提供详细解释和示例
    """
    
    def __init__(self):
        self.per_codec = PERCodec()
    
    def explain_tlv(self, tlv: TLV) -> str:
        """
        详细解释 TLV 结构
        """
        output = []
        output.append("📚 TLV 结构详解")
        output.append("=" * 50)
        output.append("")
        
        # Tag 解释
        tag_name = get_tag_name(tlv.tag)
        tag_class = (tlv.tag >> 6) & 0x03
        tag_constructed = (tlv.tag >> 5) & 0x01
        tag_number = tlv.tag & 0x1F
        
        output.append("🏷️  Tag (标签):")
        output.append(f"   值：0x{tlv.tag:02X}")
        output.append(f"   名称：{tag_name}")
        output.append(f"   类别：{'UNIVERSAL' if tag_class == 0 else 'APPLICATION/CONTEXT/PRIVATE'}")
        output.append(f"   构造：{'是 (构造类型)' if tag_constructed else '否 (基本类型)'}")
        output.append(f"   编号：{tag_number}")
        output.append("")
        
        # Length 解释
        output.append("📏 Length (长度):")
        output.append(f"   值：{tlv.length} 字节")
        if tlv.length < 128:
            output.append(f"   编码：短形式 (1 字节)")
        else:
            output.append(f"   编码：长形式 (多字节)")
        output.append("")
        
        # Value 解释
        output.append("📦 Value (值):")
        output.append(f"   十六进制：{tlv.value.hex().upper()}")
        output.append(f"   二进制：{tlv.to_binary_string()}")
        output.append("")
        
        # 完整编码
        output.append("🔗 完整编码:")
        full_bytes = tlv.to_bytes()
        output.append(f"   {full_bytes.hex().upper()}")
        output.append(f"   总字节数：{len(full_bytes)}")
        
        return '\n'.join(output)
    
    def explain_ber_encoding(self, value: int) -> str:
        """
        解释整数的 BER 编码过程
        """
        output = []
        output.append("📘 BER 编码步骤演示")
        output.append("=" * 50)
        output.append(f"要编码的值：{value}")
        output.append("")
        
        # 步骤 1: 确定 Tag
        output.append("步骤 1️⃣: 确定 Tag")
        output.append("   INTEGER 的 Tag = 0x02 (UNIVERSAL, 基本类型，编号 2)")
        output.append("")
        
        # 步骤 2: 编码 Value
        tlv = encode_integer(value)
        output.append("步骤 2️⃣: 编码 Value")
        output.append(f"   {value} 转换为字节：{tlv.value.hex().upper()}")
        output.append(f"   字节数：{len(tlv.value)}")
        output.append("")
        
        # 步骤 3: 编码 Length
        output.append("步骤 3️⃣: 编码 Length")
        output.append(f"   长度值：{tlv.length}")
        if tlv.length < 128:
            output.append(f"   因为 {tlv.length} < 128，使用短形式")
            output.append(f"   Length 字节：0x{tlv.length:02X}")
        else:
            output.append(f"   因为 {tlv.length} >= 128，使用长形式")
        output.append("")
        
        # 步骤 4: 组合
        output.append("步骤 4️⃣: 组合 TLV")
        full_bytes = tlv.to_bytes()
        output.append(f"   Tag:    0x{tlv.tag:02X}")
        output.append(f"   Length: 0x{tlv.length:02X}")
        output.append(f"   Value:  {tlv.value.hex().upper()}")
        output.append(f"   ─────────────────────")
        output.append(f"   结果：  {full_bytes.hex().upper()}")
        
        return '\n'.join(output)
    
    def compare_ber_per(self, value: int, min_val: int = 0, max_val: int = 255) -> str:
        """
        对比 BER 和 PER 编码
        """
        output = []
        output.append("📊 BER vs PER 编码对比")
        output.append("=" * 60)
        output.append(f"值：{value} (范围约束：{min_val} ~ {max_val})")
        output.append("")
        
        # BER 编码
        ber_tlv = encode_integer(value)
        ber_bytes = ber_tlv.to_bytes()
        
        output.append("📘 BER (Basic Encoding Rules):")
        output.append(f"   编码：{ber_bytes.hex().upper()}")
        output.append(f"   总比特数：{len(ber_bytes) * 8}")
        output.append(f"   结构：Tag({8}bits) + Length({8}bits) + Value({len(ber_tlv.value)*8}bits)")
        output.append("")
        
        # PER 编码
        per_bits = self.per_codec.encode_integer_per(value, min_val, max_val)
        
        output.append("📗 PER (Packed Encoding Rules):")
        output.append(f"   编码：{per_bits}")
        output.append(f"   总比特数：{len(per_bits)}")
        output.append(f"   说明：仅使用范围所需的最小位数")
        output.append("")
        
        # 对比分析
        ber_bits = len(ber_bytes) * 8
        per_bit_count = len(per_bits)
        savings = ber_bits - per_bit_count
        savings_percent = (savings / ber_bits) * 100 if ber_bits > 0 else 0
        
        output.append("💡 分析:")
        output.append(f"   BER 使用 {ber_bits} 比特")
        output.append(f"   PER 使用 {per_bit_count} 比特")
        output.append(f"   PER 节省 {savings} 比特 ({savings_percent:.1f}%)")
        output.append("")
        output.append("🎯 结论：PER 更适合无线传输（如 3GPP 空口），因为更紧凑！")
        
        return '\n'.join(output)
    
    def explain_3gpp_example(self, message_type: str) -> str:
        """
        解释 3GPP 协议消息
        """
        from tdd_examples import RRCExamples, SIBExamples, NASExamples
        
        output = []
        output.append(f"📡 3GPP 协议详解：{message_type}")
        output.append("=" * 60)
        
        if message_type.lower() == "rrc connection request":
            example = RRCExamples.rrc_connection_request()
            output.append(f"消息：{example['name']}")
            output.append(f"描述：{example['description']}")
            output.append(f"方向：{example['direction']}")
            output.append(f"信道：{example['channel']}")
            output.append("")
            output.append("📋 字段说明:")
            for field, info in example['fields'].items():
                output.append(f"   • {field}: {info['description']}")
                output.append(f"     类型：{info['type']}, 大小：{info.get('size', '可变')}")
        
        elif message_type.lower() == "sib1":
            example = SIBExamples.sib1()
            output.append(f"消息：{example['name']}")
            output.append(f"描述：{example['description']}")
            output.append(f"广播：{example['broadcast']}")
            output.append(f"周期：{example['periodicity']}")
            output.append("")
            output.append("📋 关键字段:")
            output.append("   • cellAccessRelatedInfo - 小区接入信息")
            output.append("     - PLMN 标识列表")
            output.append("     - 小区 ID (28 bits)")
            output.append("     - 跟踪区码 (16 bits)")
            output.append("   • cellSelectionInfo - 小区选择信息")
            output.append("   • freqBandIndicator - 频段指示")
            output.append("   • schedulingInfoList - 其他 SIB 调度信息")
        
        elif message_type.lower() == "attach request":
            example = NASExamples.attach_request()
            output.append(f"消息：{example['name']}")
            output.append(f"层级：{example['layer']}")
            output.append("")
            output.append("📋 消息结构:")
            output.append("   1. 协议鉴别符 (4 bits) = 0x07 (EPS MM)")
            output.append("   2. 安全头类型 (4 bits)")
            output.append("   3. 消息类型 (8 bits) = 0x41")
            output.append("   4. 附着类型 (4 bits)")
            output.append("   5. EPS 移动标识 (可变)")
            output.append("   6. UE 网络能力")
            output.append("   7. ESM 容器")
        
        else:
            output.append(f"未知消息类型：{message_type}")
            output.append("支持的类型：'RRC Connection Request', 'SIB1', 'Attach Request'")
        
        return '\n'.join(output)


class InteractiveDemo:
    """
    互动演示 - 可视化编解码过程
    """
    
    @staticmethod
    def visualize_encoding(value: int) -> str:
        """
        可视化编码过程（ASCII 艺术）
        """
        tlv = encode_integer(value)
        full_bytes = tlv.to_bytes()
        
        output = []
        output.append("")
        output.append("╔════════════════════════════════════════════╗")
        output.append("║         BER 编码可视化                     ║")
        output.append("╠════════════════════════════════════════════╣")
        output.append("")
        
        # Tag
        output.append("  ┌─────────┐")
        output.append(f"  │  TAG  │  0x{tlv.tag:02X} = {tlv.tag:08b}")
        output.append("  └────┬────┘")
        output.append("       │")
        
        # Length
        output.append("  ┌─────────┐")
        output.append(f"  │LENGTH │  0x{tlv.length:02X} = {tlv.length:08b}")
        output.append("  └────┬────┘")
        output.append("       │")
        
        # Value
        value_hex = tlv.value.hex().upper()
        output.append("  ┌─────────┐")
        output.append(f"  │ VALUE │  {value_hex}")
        output.append("  └────┬────┘")
        output.append("       │")
        output.append("       ▼")
        output.append("  ┌─────────────────────────┐")
        output.append(f"  │  RESULT: {full_bytes.hex().upper()} │")
        output.append("  └─────────────────────────┘")
        output.append("")
        
        return '\n'.join(output)
    
    @staticmethod
    def bit_level_view(data: bytes) -> str:
        """
        比特级视图 - 显示每个比特
        """
        output = []
        output.append("🔬 比特级视图:")
        output.append("")
        
        for i, byte in enumerate(data):
            bits = f'{byte:08b}'
            # 分组显示（每 4 比特一组）
            grouped = bits[:4] + ' ' + bits[4:]
            output.append(f"  Byte {i}: {grouped}  (0x{byte:02X} = {byte:3d})")
        
        return '\n'.join(output)


if __name__ == "__main__":
    # 演示教学功能
    teacher = Teacher()
    
    print("=== ASN.1 教学演示 ===\n")
    
    # 课程列表
    print("📚 可用课程:")
    for lesson in LessonPlan.list_lessons():
        print(f"   {lesson['id']}. {lesson['title']} ({lesson['duration']})")
    print()
    
    # TLV 解释示例
    tlv = encode_integer(42)
    print(teacher.explain_tlv(tlv))
    print()
    
    # BER vs PER 对比
    print(teacher.compare_ber_per(42, 0, 255))
    print()
    
    # 3GPP 示例
    print(teacher.explain_3gpp_example("RRC Connection Request"))
