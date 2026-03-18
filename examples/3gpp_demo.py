# -*- coding: utf-8 -*-
"""
3GPP 协议示例
演示 RRC、SIB、NAS 消息的 ASN.1 编码
"""

import sys
import os

# Fix Windows console Unicode encoding
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from tdd_examples import RRCExamples, SIBExamples, NASExamples
from asn1_core import PERCodec

# RRC Connection Request
print("=" * 60)
print("📡 RRC Connection Request")
print("=" * 60)

rrc = RRCExamples.rrc_connection_request()
print(f"消息：{rrc['name']}")
print(f"描述：{rrc['description']}")
print(f"方向：{rrc['direction']}")
print(f"信道：{rrc['channel']}")

print("\n字段说明:")
for field_name, field_info in rrc['fields'].items():
    if isinstance(field_info, dict):
        print(f"  • {field_name}: {field_info['description']}")
        print(f"    类型：{field_info['type']}, 大小：{field_info.get('size', '可变')}")

print("\n编码示例:")
enc = rrc['encoding_example']
print(f"  UE Identity: {enc['ue_identity_bits']}")
print(f"  Cause: {enc['cause_bits']}")
print(f"  总比特数：{enc['total_bits_length']}")
print(f"  十六进制：{enc['hex']}")
print()

# SIB1
print("=" * 60)
print("📡 SIB1 (System Information Block)")
print("=" * 60)

sib1 = SIBExamples.sib1()
print(f"消息：{sib1['name']}")
print(f"描述：{sib1['description']}")
print(f"广播：{sib1['broadcast']}")
print(f"周期：{sib1['periodicity']}")

print("\n主要字段:")
for field_name, field_info in sib1['fields'].items():
    if isinstance(field_info, dict):
        print(f"  {field_name}:")
        for subfield, desc in field_info.items():
            print(f"    - {subfield}: {desc}")
print()

# NAS Attach Request
print("=" * 60)
print("📡 NAS Attach Request")
print("=" * 60)

nas = NASExamples.attach_request()
print(f"消息：{nas['name']}")
print(f"层级：{nas['layer']}")

print("\n字段:")
for field_name, field_info in nas['fields'].items():
    if isinstance(field_info, dict):
        print(f"  • {field_name}: {field_info.get('description', field_info.get('value', 'N/A'))}")
    else:
        print(f"  • {field_name}: {field_info}")
