# -*- coding: utf-8 -*-
"""
测验示例
演示如何使用测验引擎进行自我测试
"""

import sys
import os

# Fix Windows console Unicode encoding
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from quiz import QuizEngine, DecodingChallenge, PracticeMode

# 测验引擎
print("=" * 60)
print("📝 测验引擎演示")
print("=" * 60)

engine = QuizEngine()
result = engine.run_quiz(num_questions=3, difficulty="medium")
print(f"得分：{result['score']} ({result['percentage']})")
print()

# 解码挑战
print("=" * 60)
print("🔓 解码挑战")
print("=" * 60)

for i in range(3):
    challenge = DecodingChallenge.generate_challenge("medium")
    print(f"\n挑战 {i+1}:")
    print(f"  类型：{challenge['type']}")
    print(f"  编码：{challenge['encoded_hex']}")
    print(f"  提示：{challenge['hint']}")
    print(f"  答案：{challenge['answer']}")

print()

# 练习模式
print("=" * 60)
print("✏️  练习模式")
print("=" * 60)
print(PracticeMode.list_modes())
