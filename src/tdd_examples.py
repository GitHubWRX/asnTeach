# -*- coding: utf-8 -*-
"""
3GPP 协议 ASN.1 实例
包含 RRC、NAS、SIB 等空口消息的 ASN.1 定义和编解码示例
"""

from asn1_core import TLV, encode_integer, encode_sequence, encode_bit_string, encode_octet_string, decode_ber, PERCodec


# ============================================================
# 3GPP RRC (Radio Resource Control) 消息示例
# ============================================================

class RRCExamples:
    """RRC 协议消息示例"""
    
    @staticmethod
    def rrc_connection_request() -> dict:
        """
        RRC Connection Request 消息
        用于 UE 请求建立 RRC 连接
        
        ASN.1 定义 (简化):
        RRCConnectionRequest ::= SEQUENCE {
            criticalExtensions CHOICE {
                rrcConnectionRequest-r8 SEQUENCE {
                    ue-Identity InitialUE-Identity,
                    establishmentCause EstablishmentCause,
                    spare BIT STRING (SIZE (1))
                }
            }
        }
        
        InitialUE-Identity ::= CHOICE {
            s-TMSI BIT STRING (SIZE (40)),
            randomValue BIT STRING (SIZE (40))
        }
        
        EstablishmentCause ::= ENUMERATED {
            emergency, highPriorityAccess, mt-Access,
            mo-Signalling, mo-Data, spare3, spare2, spare1
        }
        """
        return {
            "name": "RRC Connection Request",
            "description": "UE 请求建立 RRC 连接",
            "direction": "UL (Uplink)",
            "channel": "CCCH (Common Control Channel)",
            "fields": {
                "ue-Identity": {
                    "type": "InitialUE-Identity",
                    "description": "UE 标识（S-TMSI 或随机值）",
                    "size": "40 bits",
                    "example": "0x123456789A"
                },
                "establishmentCause": {
                    "type": "ENUMERATED",
                    "description": "建立原因",
                    "values": {
                        0: "emergency",
                        1: "highPriorityAccess",
                        2: "mt-Access",
                        3: "mo-Signalling",
                        4: "mo-Data"
                    },
                    "example": "mo-Data (4)"
                },
                "spare": {
                    "type": "BIT STRING",
                    "description": "保留位",
                    "size": "1 bit",
                    "example": "0"
                }
            },
            "encoding_example": RRCExamples._encode_rrc_connection_request()
        }
    
    @staticmethod
    def _encode_rrc_connection_request() -> dict:
        """编码 RRC Connection Request 示例"""
        # 简化编码演示
        # UE Identity (randomValue): 40 bits = 0x123456789A
        ue_id_bits = "0001001000110100010101100111100010011010"
        
        # Establishment Cause: mo-Data = 4 (3 bits)
        cause_bits = "100"
        
        # Spare: 1 bit
        spare_bit = "0"
        
        # 合并所有比特
        all_bits = ue_id_bits + cause_bits + spare_bit
        
        per_codec = PERCodec()
        
        return {
            "ue_identity_bits": ue_id_bits,
            "cause_bits": cause_bits,
            "spare_bit": spare_bit,
            "total_bits": all_bits,
            "total_bits_length": len(all_bits),
            "hex": per_codec.bits_to_hex(all_bits)
        }
    
    @staticmethod
    def rrc_connection_setup() -> dict:
        """
        RRC Connection Setup 消息
        网络侧响应 UE 的连接请求
        
        ASN.1 定义 (简化):
        RRCConnectionSetup ::= SEQUENCE {
            rrc-TransactionIdentifier INTEGER (0..3),
            criticalExtensions SEQUENCE {
                rrcConnectionSetup-r8 SEQUENCE {
                    radioResourceConfigDedicated RadioResourceConfigDedicated,
                    dedicatedInfoNASList DedicatedInfoNASList OPTIONAL
                }
            }
        }
        """
        return {
            "name": "RRC Connection Setup",
            "description": "网络侧配置 RRC 连接参数",
            "direction": "DL (Downlink)",
            "channel": "DCCH (Dedicated Control Channel)",
            "fields": {
                "rrc-TransactionIdentifier": {
                    "type": "INTEGER (0..3)",
                    "description": "事务标识符",
                    "size": "2 bits",
                    "example": "0"
                },
                "radioResourceConfigDedicated": {
                    "type": "SEQUENCE",
                    "description": "专用无线资源配置",
                    "subfields": [
                        "srb-ToAddList (SRB 添加列表)",
                        "drb-ToAddList (DRB 添加列表)",
                        "mac-MainConfig (MAC 配置)",
                        "sps-Config (半持续调度配置)"
                    ]
                }
            }
        }
    
    @staticmethod
    def rrc_connection_reconfiguration() -> dict:
        """
        RRC Connection Reconfiguration 消息
        用于修改 RRC 连接（如切换、承载修改等）
        """
        return {
            "name": "RRC Connection Reconfiguration",
            "description": "修改 RRC 连接配置（切换、承载修改等）",
            "direction": "DL (Downlink)",
            "channel": "DCCH",
            "common_uses": [
                "Handover (切换)",
                "Radio Bearer Setup/Modify/Release",
                "Measurement Configuration",
                "Mobility Control Information"
            ]
        }


# ============================================================
# 系统信息块 (SIB) 示例
# ============================================================

class SIBExamples:
    """系统信息块示例"""
    
    @staticmethod
    def sib1() -> dict:
        """
        SIB1 - 系统信息块类型 1
        包含小区接入相关信息和其他 SIB 的调度信息
        
        ASN.1 定义 (简化):
        SystemInformationBlockType1 ::= SEQUENCE {
            cellAccessRelatedInfo CellAccessRelatedInfo,
            cellSelectionInfo CellSelectionInfoSIB,
            p-Max INTEGER (-30..33) OPTIONAL,
            freqBandIndicator INTEGER (1..256),
            schedulingInfoList SchedulingInfoList,
            ...
        }
        """
        return {
            "name": "SIB1 (System Information Block Type 1)",
            "description": "小区接入信息和 SIB 调度信息",
            "broadcast": "BCCH (Broadcast Control Channel)",
            "periodicity": "80 ms",
            "fields": {
                "cellAccessRelatedInfo": {
                    "plmn-IdentityList": "PLMN 标识列表",
                    "cellIdentity": "小区 ID (28 bits)",
                    "trackingAreaCode": "跟踪区码 (16 bits)",
                    "cellBarred": "小区禁止标志 (enumerated)"
                },
                "cellSelectionInfo": {
                    "q-RxLevMin": "最小接收电平 (INTEGER -70..-22)",
                    "q-RxLevMinOffset": "偏移值"
                },
                "freqBandIndicator": {
                    "type": "INTEGER (1..256)",
                    "description": "频段指示"
                },
                "schedulingInfoList": {
                    "description": "其他 SIB 的调度信息",
                    "includes": "SIB2-SIB13 的映射和周期"
                }
            },
            "encoding_note": "SIB1 使用 ASN.1 PER 编码，因为需要在广播信道上高效传输"
        }
    
    @staticmethod
    def sib2() -> dict:
        """
        SIB2 - 系统信息块类型 2
        包含无线资源配置信息
        """
        return {
            "name": "SIB2",
            "description": "无线资源配置信息",
            "broadcast": "BCCH",
            "fields": {
                "radioResourceConfigCommon": {
                    "rach-ConfigCommon": "RACH 配置",
                    "bcch-Config": "BCCH 配置",
                    "pcch-Config": "PCCH 配置",
                    "prach-Config": "PRACH 配置",
                    "pdsch-ConfigCommon": "PDSCH 配置",
                    "pusch-ConfigCommon": "PUSCH 配置",
                    "pucch-ConfigCommon": "PUCCH 配置",
                    "soundingRS-UL-ConfigCommon": "SRS 配置",
                    "uplinkPowerControlCommon": "上行功率控制"
                }
            }
        }


# ============================================================
# NAS (Non-Access Stratum) 消息示例
# ============================================================

class NASExamples:
    """NAS 层消息示例"""
    
    @staticmethod
    def attach_request() -> dict:
        """
        Attach Request - 附着请求
        UE 请求附着到网络
        
        NAS 消息格式:
        - 协议鉴别符 (4 bits)
        - 安全头类型 (4 bits)
        - 消息类型 (8 bits)
        - NAS 密钥集标识 (4 bits)
        - 附着类型 (4 bits)
        - EPS 移动标识 (可变)
        - ...
        """
        return {
            "name": "Attach Request",
            "description": "UE 请求附着到 EPS 网络",
            "layer": "NAS (Non-Access Stratum)",
            "fields": {
                "protocolDiscriminator": {
                    "type": "4 bits",
                    "value": "0x07 (EPS mobility management)"
                },
                "securityHeaderType": {
                    "type": "4 bits",
                    "values": {
                        0: "Plain NAS message",
                        1: "Integrity protected",
                        2: "Integrity + ciphered",
                        6: "Security protected"
                    }
                },
                "messageType": {
                    "type": "8 bits",
                    "value": "0x41 (Attach Request)"
                },
                "epsAttachType": {
                    "type": "4 bits",
                    "values": {
                        1: "EPS attach",
                        2: "Combined EPS/IMSI attach",
                        3: "EPS emergency attach"
                    }
                },
                "epsMobileIdentity": {
                    "type": "Variable",
                    "description": "EPS 移动标识（GUTI、IMEI 等）"
                },
                "ueNetworkCapability": "UE 网络能力",
                "esmkontainer": "ESM 容器（PDN 连接请求）"
            }
        }
    
    @staticmethod
    def attach_accept() -> dict:
        """Attach Accept - 附着接受"""
        return {
            "name": "Attach Accept",
            "description": "网络接受 UE 的附着请求",
            "layer": "NAS",
            "fields": {
                "epsAttachResult": "附着结果",
                "t3412Value": "T3412 定时器值（周期性 TAU）",
                "guti": "分配的 GUTI（可选）",
                "taiList": "跟踪区标识列表",
                "epsBearerContextStatus": "EPS 承载上下文状态"
            }
        }


# ============================================================
# 编码演示函数
# ============================================================

def demonstrate_rrc_encoding():
    """演示 RRC 消息编码"""
    print("=" * 60)
    print("RRC Connection Request 编码演示")
    print("=" * 60)
    
    example = RRCExamples.rrc_connection_request()
    print(f"\n消息：{example['name']}")
    print(f"描述：{example['description']}")
    print(f"方向：{example['direction']}")
    print(f"信道：{example['channel']}")
    
    print("\n字段说明:")
    for field_name, field_info in example['fields'].items():
        print(f"\n  {field_name}:")
        print(f"    类型：{field_info['type']}")
        print(f"    说明：{field_info['description']}")
        if 'size' in field_info:
            print(f"    大小：{field_info['size']}")
        if 'example' in field_info:
            print(f"    示例：{field_info['example']}")
    
    print("\n编码示例 (PER):")
    enc = example['encoding_example']
    print(f"  UE Identity 比特：{enc['ue_identity_bits']}")
    print(f"  Cause 比特：{enc['cause_bits']}")
    print(f"  Spare 比特：{enc['spare_bit']}")
    print(f"  总比特数：{enc['total_bits_length']}")
    print(f"  十六进制：{enc['hex']}")


def demonstrate_sib_structure():
    """演示 SIB 结构"""
    print("\n" + "=" * 60)
    print("SIB1 结构说明")
    print("=" * 60)
    
    sib1 = SIBExamples.sib1()
    print(f"\n名称：{sib1['name']}")
    print(f"描述：{sib1['description']}")
    print(f"广播信道：{sib1['broadcast']}")
    print(f"周期：{sib1['periodicity']}")
    
    print("\n主要字段:")
    for field_name, field_info in sib1['fields'].items():
        print(f"\n  {field_name}:")
        if isinstance(field_info, dict):
            for subfield, desc in field_info.items():
                print(f"    - {subfield}: {desc}")
        else:
            print(f"    {field_info}")


if __name__ == "__main__":
    demonstrate_rrc_encoding()
    demonstrate_sib_structure()
    
    print("\n" + "=" * 60)
    print("NAS 消息示例：Attach Request")
    print("=" * 60)
    nas = NASExamples.attach_request()
    print(f"\n消息：{nas['name']}")
    print(f"层级：{nas['layer']}")
    print("\n字段:")
    for field_name, field_info in nas['fields'].items():
        if isinstance(field_info, dict):
            print(f"\n  {field_name}:")
            print(f"    类型：{field_info.get('type', 'N/A')}")
            print(f"    说明：{field_info.get('description', field_info.get('value', ''))}")
        else:
            print(f"  - {field_name}: {field_info}")
