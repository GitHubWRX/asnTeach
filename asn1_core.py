# -*- coding: utf-8 -*-
"""
ASN.1 Core Encoding/Decoding Module
支持 BER (Basic Encoding Rules) 和 PER (Packed Encoding Rules)
以 3GPP 协议为例进行教学演示
"""

from typing import Any, Dict, List, Tuple, Union
from dataclasses import dataclass
from enum import Enum


class TagClass(Enum):
    """ASN.1 标签类别"""
    UNIVERSAL = 0b00
    APPLICATION = 0b01
    CONTEXT = 0b10
    PRIVATE = 0b11


class TagNumber(Enum):
    """ASN.1 通用标签号"""
    INTEGER = 0x02
    BIT_STRING = 0x03
    OCTET_STRING = 0x04
    NULL = 0x05
    OBJECT_IDENTIFIER = 0x06
    SEQUENCE = 0x30
    SET = 0x31
    PRINTABLE_STRING = 0x13
    UTF8_STRING = 0x0C
    BOOLEAN = 0x01


@dataclass
class TLV:
    """Tag-Length-Value 结构"""
    tag: int
    length: int
    value: bytes
    
    def to_bytes(self) -> bytes:
        """编码为 BER 格式"""
        tag_bytes = bytes([self.tag])
        length_bytes = encode_length(self.length)
        return tag_bytes + length_bytes + self.value
    
    def to_binary_string(self) -> str:
        """转换为二进制字符串用于教学"""
        return ' '.join(f'{b:08b}' for b in self.to_bytes())
    
    def explain(self) -> str:
        """生成教学解释"""
        tag_name = get_tag_name(self.tag)
        explanation = []
        explanation.append(f"📌 Tag: 0x{self.tag:02X} ({tag_name})")
        explanation.append(f"📏 Length: {self.length} bytes")
        explanation.append(f"📦 Value: {self.value.hex().upper()}")
        explanation.append(f"🔢 Binary: {self.to_binary_string()}")
        return '\n'.join(explanation)


def encode_length(length: int) -> bytes:
    """
    编码长度字段（BER 规则）
    - 短形式：长度 < 128，直接用 1 字节
    - 长形式：长度 >= 128，第一字节最高位为 1，低 7 位表示后续字节数
    """
    if length < 128:
        return bytes([length])
    else:
        # 计算需要多少字节表示长度
        length_bytes = []
        temp = length
        while temp > 0:
            length_bytes.insert(0, temp & 0xFF)
            temp >>= 8
        # 第一字节：最高位 1 + 后续字节数
        first_byte = 0x80 | len(length_bytes)
        return bytes([first_byte]) + bytes(length_bytes)


def decode_length(data: bytes, offset: int) -> Tuple[int, int]:
    """
    解码长度字段
    返回：(长度值，消耗的字节数)
    """
    first_byte = data[offset]
    if first_byte < 128:
        return first_byte, 1
    else:
        num_bytes = first_byte & 0x7F
        length = 0
        for i in range(num_bytes):
            length = (length << 8) | data[offset + 1 + i]
        return length, 1 + num_bytes


def get_tag_name(tag: int) -> str:
    """获取标签名称"""
    tag_num = tag & 0x1F
    tag_class = (tag >> 6) & 0x03
    is_constructed = (tag >> 5) & 0x01
    
    class_names = {
        0b00: "UNIVERSAL",
        0b01: "APPLICATION",
        0b10: "CONTEXT",
        0b11: "PRIVATE"
    }
    
    # 使用低 5 位作为 tag number
    # 注意：SEQUENCE (0x30) 和 SET (0x31) 的低 5 位分别是 0x10 和 0x11
    tag_names = {
        0x02: "INTEGER",
        0x03: "BIT STRING",
        0x04: "OCTET STRING",
        0x05: "NULL",
        0x06: "OBJECT IDENTIFIER",
        0x10: "SEQUENCE",  # 0x30 & 0x1F = 0x10 (constructed)
        0x11: "SET",       # 0x31 & 0x1F = 0x11 (constructed)
        0x13: "PRINTABLE STRING",
        0x0C: "UTF8 STRING",
        0x01: "BOOLEAN"
    }
    
    name = tag_names.get(tag_num, f"UNKNOWN(0x{tag_num:02X})")
    return f"{class_names.get(tag_class, 'UNKNOWN')}::{name}"


def encode_integer(value: int) -> TLV:
    """编码 INTEGER 类型"""
    # 将整数转换为字节（大端序，带符号）
    if value >= 0:
        byte_length = (value.bit_length() + 7) // 8
        if byte_length == 0:
            byte_length = 1
        value_bytes = value.to_bytes(byte_length, 'big', signed=False)
        # 如果最高位是 1，需要添加前导 0 字节表示正数
        if value_bytes[0] & 0x80:
            value_bytes = b'\x00' + value_bytes
    else:
        # 负数处理
        byte_length = (value.bit_length() + 8) // 8
        value_bytes = value.to_bytes(byte_length, 'big', signed=True)
    
    return TLV(tag=TagNumber.INTEGER.value, length=len(value_bytes), value=value_bytes)


def decode_integer(data: bytes) -> int:
    """解码 INTEGER 类型"""
    return int.from_bytes(data, 'big', signed=True)


def encode_sequence(elements: List[TLV]) -> TLV:
    """编码 SEQUENCE 类型"""
    content = b''.join(elem.to_bytes() for elem in elements)
    return TLV(tag=TagNumber.SEQUENCE.value, length=len(content), value=content)


def encode_bit_string(bits: str) -> TLV:
    """编码 BIT STRING 类型"""
    # 补齐到 8 的倍数
    unused_bits = (8 - len(bits) % 8) % 8
    padded_bits = bits + '0' * unused_bits
    
    # 转换为字节
    value_bytes = bytes(int(padded_bits[i:i+8], 2) for i in range(0, len(padded_bits), 8))
    # 第一字节表示未使用的位数
    value_bytes = bytes([unused_bits]) + value_bytes
    
    return TLV(tag=TagNumber.BIT_STRING.value, length=len(value_bytes), value=value_bytes)


def encode_octet_string(data: bytes) -> TLV:
    """编码 OCTET STRING 类型"""
    return TLV(tag=TagNumber.OCTET_STRING.value, length=len(data), value=data)


def decode_ber(data: bytes) -> List[TLV]:
    """解码 BER 编码数据"""
    elements = []
    offset = 0
    
    while offset < len(data):
        tag = data[offset]
        offset += 1
        
        length, length_bytes = decode_length(data, offset)
        offset += length_bytes
        
        value = data[offset:offset + length]
        offset += length
        
        elements.append(TLV(tag=tag, length=length, value=value))
    
    return elements


# ============================================================
# PER (Packed Encoding Rules) 简化实现 - 用于教学
# ============================================================

class PERCodec:
    """
    PER 编解码器（简化版，用于教学）
    PER 比 BER 更紧凑，适合无线传输
    """
    
    def __init__(self):
        self.bits = []
    
    def encode_integer_per(self, value: int, min_val: int, max_val: int) -> str:
        """
        编码带范围的 INTEGER（PER 规则）
        使用最少的位数表示范围内的值
        """
        range_size = max_val - min_val + 1
        bits_needed = (range_size - 1).bit_length()
        
        normalized = value - min_val
        bit_string = format(normalized, f'0{bits_needed}b')
        return bit_string
    
    def decode_integer_per(self, bit_string: str, min_val: int, max_val: int) -> int:
        """解码 PER 编码的 INTEGER"""
        range_size = max_val - min_val + 1
        bits_needed = (range_size - 1).bit_length()
        
        normalized = int(bit_string[:bits_needed], 2)
        return normalized + min_val
    
    def encode_bit_string_per(self, bits: str, size: int = None) -> str:
        """编码 BIT STRING（PER）"""
        if size is not None:
            # 固定长度，直接输出
            return bits[:size]
        else:
            # 可变长度，先编码长度
            length_bits = format(len(bits), '08b')
            return length_bits + bits
    
    def bits_to_hex(self, bits: str) -> str:
        """将比特串转换为十六进制"""
        # 补齐到 8 的倍数
        padded = bits + '0' * (8 - len(bits) % 8) if len(bits) % 8 else bits
        hex_chars = []
        for i in range(0, len(padded), 8):
            byte = int(padded[i:i+8], 2)
            hex_chars.append(f'{byte:02X}')
        return ' '.join(hex_chars)


# ============================================================
# 教学辅助函数
# ============================================================

def visual_compare_ber_per(value: int, min_val: int = 0, max_val: int = 255) -> str:
    """
    对比 BER 和 PER 编码的差异
    用于教学演示
    """
    # BER 编码
    ber_tlv = encode_integer(value)
    ber_bytes = ber_tlv.to_bytes()
    
    # PER 编码
    per_codec = PERCodec()
    per_bits = per_codec.encode_integer_per(value, min_val, max_val)
    
    output = []
    output.append("=" * 50)
    output.append(f"值：{value} (范围：{min_val}-{max_val})")
    output.append("=" * 50)
    output.append("")
    output.append("📘 BER 编码:")
    output.append(f"   十六进制：{ber_bytes.hex().upper()}")
    output.append(f"   字节数：{len(ber_bytes)}")
    output.append(f"   二进制：{ber_tlv.to_binary_string()}")
    output.append(ber_tlv.explain())
    output.append("")
    output.append("📗 PER 编码:")
    output.append(f"   比特串：{per_bits}")
    output.append(f"   比特数：{len(per_bits)}")
    output.append(f"   十六进制：{per_codec.bits_to_hex(per_bits)}")
    output.append("")
    output.append(f"💡 节省：BER 用 {len(ber_bytes)*8} 比特，PER 用 {len(per_bits)} 比特")
    
    return '\n'.join(output)


if __name__ == "__main__":
    # 演示
    print("ASN.1 编解码演示\n")
    
    # 示例 1: 编码整数
    tlv = encode_integer(42)
    print("编码整数 42:")
    print(tlv.explain())
    print()
    
    # 示例 2: BER vs PER 对比
    print(visual_compare_ber_per(42, 0, 255))
