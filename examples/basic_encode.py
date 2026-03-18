# -*- coding: utf-8 -*-
"""
基础编码示例
演示如何使用 ASN.1 编解码工具
"""

import sys
import os

# Fix Windows console Unicode encoding
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from asn1_core import encode_integer, decode_ber, PERCodec, visual_compare_ber_per

# 示例 1: BER 编码
print("=" * 50)
print("示例 1: BER 编码")
print("=" * 50)

value = 42
tlv = encode_integer(value)
print(f"整数值：{value}")
print(f"BER 编码：{tlv.to_bytes().hex().upper()}")
print(f"二进制：{tlv.to_binary_string()}")
print()

# 示例 2: PER 编码
print("=" * 50)
print("示例 2: PER 编码")
print("=" * 50)

codec = PERCodec()
per_bits = codec.encode_integer_per(42, 0, 255)
print(f"整数值：42 (范围 0-255)")
print(f"PER 编码：{per_bits}")
print(f"十六进制：{codec.bits_to_hex(per_bits)}")
print()

# 示例 3: BER vs PER 对比
print("=" * 50)
print("示例 3: BER vs PER 对比")
print("=" * 50)
print(visual_compare_ber_per(42, 0, 255))
