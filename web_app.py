# -*- coding: utf-8 -*-
"""
ASN.1 编解码教学小程序 - Web 界面
使用 Flask 提供图形化操作界面
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from flask import Flask, render_template_string, request, jsonify
from asn1_core import (
    TLV, encode_integer, encode_sequence, encode_bit_string,
    encode_octet_string, decode_ber, PERCodec, visual_compare_ber_per,
    get_tag_name
)
from teacher import Teacher, LessonPlan, InteractiveDemo
from quiz import QuizEngine, DecodingChallenge, PracticeMode
from tdd_examples import RRCExamples, SIBExamples, NASExamples

app = Flask(__name__)
teacher = Teacher()
quiz_engine = QuizEngine()
per_codec = PERCodec()

# HTML 模板
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>📡 ASN.1 编解码教学工具</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        .container {
            max-width: 1200px;
            margin: 0 auto;
        }
        h1 {
            color: white;
            text-align: center;
            margin-bottom: 30px;
            font-size: 2em;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }
        .nav-tabs {
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
            margin-bottom: 20px;
            justify-content: center;
        }
        .nav-tab {
            padding: 12px 24px;
            background: rgba(255,255,255,0.2);
            border: none;
            border-radius: 8px;
            color: white;
            cursor: pointer;
            font-size: 14px;
            transition: all 0.3s;
        }
        .nav-tab:hover, .nav-tab.active {
            background: white;
            color: #667eea;
        }
        .panel {
            background: white;
            border-radius: 12px;
            padding: 24px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.2);
            display: none;
        }
        .panel.active { display: block; }
        .form-group {
            margin-bottom: 16px;
        }
        label {
            display: block;
            margin-bottom: 8px;
            font-weight: 600;
            color: #333;
        }
        input, select {
            width: 100%;
            padding: 12px;
            border: 2px solid #e0e0e0;
            border-radius: 8px;
            font-size: 14px;
            transition: border-color 0.3s;
        }
        input:focus, select:focus {
            outline: none;
            border-color: #667eea;
        }
        button.action-btn {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            padding: 12px 32px;
            border-radius: 8px;
            font-size: 16px;
            cursor: pointer;
            transition: transform 0.2s;
        }
        button.action-btn:hover {
            transform: translateY(-2px);
        }
        .result-box {
            background: #f8f9fa;
            border: 1px solid #e0e0e0;
            border-radius: 8px;
            padding: 16px;
            margin-top: 20px;
            font-family: "Consolas", "Monaco", monospace;
            white-space: pre-wrap;
            word-break: break-all;
        }
        .result-box h3 {
            margin-bottom: 12px;
            color: #667eea;
        }
        .grid-2 {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
        }
        .card {
            background: #f8f9fa;
            border-radius: 8px;
            padding: 16px;
            border-left: 4px solid #667eea;
        }
        .card h4 {
            color: #333;
            margin-bottom: 8px;
        }
        .card p {
            color: #666;
            font-size: 14px;
        }
        .tag-badge {
            display: inline-block;
            padding: 4px 12px;
            background: #667eea;
            color: white;
            border-radius: 20px;
            font-size: 12px;
            margin-right: 8px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>📡 ASN.1 编解码教学工具 - 3GPP 空口协议版</h1>
        
        <div class="nav-tabs">
            <button class="nav-tab active" onclick="showPanel('encode')">🔬 编码演示</button>
            <button class="nav-tab" onclick="showPanel('compare')">📊 BER vs PER</button>
            <button class="nav-tab" onclick="showPanel('3gpp')">📡 3GPP 实例</button>
            <button class="nav-tab" onclick="showPanel('quiz')">📝 测验</button>
            <button class="nav-tab" onclick="showPanel('course')">📚 课程</button>
        </div>
        
        <!-- 编码演示面板 -->
        <div id="encode" class="panel active">
            <h2>🔬 BER 编码演示</h2>
            <div class="form-group">
                <label>输入要编码的整数 (0-10000):</label>
                <input type="number" id="encodeValue" min="0" max="10000" value="42">
            </div>
            <button class="action-btn" onclick="doEncode()">开始编码</button>
            <div id="encodeResult" class="result-box" style="display:none;"></div>
        </div>
        
        <!-- BER vs PER 对比面板 -->
        <div id="compare" class="panel">
            <h2>📊 BER vs PER 编码对比</h2>
            <div class="grid-2">
                <div class="form-group">
                    <label>整数值:</label>
                    <input type="number" id="compareValue" value="42">
                </div>
                <div class="form-group">
                    <label>最小值:</label>
                    <input type="number" id="compareMin" value="0">
                </div>
                <div class="form-group">
                    <label>最大值:</label>
                    <input type="number" id="compareMax" value="255">
                </div>
            </div>
            <button class="action-btn" onclick="doCompare()">开始对比</button>
            <div id="compareResult" class="result-box" style="display:none;"></div>
        </div>
        
        <!-- 3GPP 实例面板 -->
        <div id="3gpp" class="panel">
            <h2>📡 3GPP 协议实例</h2>
            <div class="form-group">
                <label>选择消息类型:</label>
                <select id="msgType">
                    <option value="rrc_request">RRC Connection Request</option>
                    <option value="rrc_setup">RRC Connection Setup</option>
                    <option value="sib1">SIB1 (System Information Block)</option>
                    <option value="sib2">SIB2</option>
                    <option value="nas_attach">NAS Attach Request</option>
                    <option value="nas_accept">NAS Attach Accept</option>
                </select>
            </div>
            <button class="action-btn" onclick="show3GPP()">查看示例</button>
            <div id="3gppResult" class="result-box" style="display:none;"></div>
        </div>
        
        <!-- 测验面板 -->
        <div id="quiz" class="panel">
            <h2>📝 ASN.1 编解码测验</h2>
            <div class="grid-2">
                <div class="form-group">
                    <label>难度:</label>
                    <select id="quizDifficulty">
                        <option value="easy">简单</option>
                        <option value="medium" selected>中等</option>
                        <option value="hard">困难</option>
                    </select>
                </div>
                <div class="form-group">
                    <label>题目数量:</label>
                    <select id="quizCount">
                        <option value="3">3 题</option>
                        <option value="5" selected>5 题</option>
                        <option value="10">10 题</option>
                    </select>
                </div>
            </div>
            <button class="action-btn" onclick="startQuiz()">开始测验</button>
            <div id="quizResult" class="result-box" style="display:none;"></div>
        </div>
        
        <!-- 课程面板 -->
        <div id="course" class="panel">
            <h2>📚 课程列表</h2>
            <div id="courseList" class="grid-2"></div>
        </div>
    </div>
    
    <script>
        function showPanel(id) {
            document.querySelectorAll('.panel').forEach(p => p.classList.remove('active'));
            document.querySelectorAll('.nav-tab').forEach(t => t.classList.remove('active'));
            document.getElementById(id).classList.add('active');
            event.target.classList.add('active');
        }
        
        async function doEncode() {
            const value = parseInt(document.getElementById('encodeValue').value);
            const res = await fetch('/api/encode', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({value})
            });
            const data = await res.json();
            document.getElementById('encodeResult').style.display = 'block';
            document.getElementById('encodeResult').innerHTML = data.result;
        }
        
        async function doCompare() {
            const value = parseInt(document.getElementById('compareValue').value);
            const min = parseInt(document.getElementById('compareMin').value);
            const max = parseInt(document.getElementById('compareMax').value);
            const res = await fetch('/api/compare', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({value, min, max})
            });
            const data = await res.json();
            document.getElementById('compareResult').style.display = 'block';
            document.getElementById('compareResult').innerHTML = '<h3>对比结果</h3>' + data.result.replace(/\\n/g, '<br>');
        }
        
        async function show3GPP() {
            const msgType = document.getElementById('msgType').value;
            const res = await fetch('/api/3gpp', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({type: msgType})
            });
            const data = await res.json();
            document.getElementById('3gppResult').style.display = 'block';
            document.getElementById('3gppResult').innerHTML = data.result;
        }
        
        async function startQuiz() {
            const difficulty = document.getElementById('quizDifficulty').value;
            const count = parseInt(document.getElementById('quizCount').value);
            const res = await fetch('/api/quiz', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({difficulty, count})
            });
            const data = await res.json();
            document.getElementById('quizResult').style.display = 'block';
            document.getElementById('quizResult').innerHTML = data.result;
        }
        
        // 加载课程列表
        fetch('/api/courses')
            .then(r => r.json())
            .then(data => {
                const html = data.courses.map(c => 
                    `<div class="card"><h4>${c.id}. ${c.title}</h4><p>时长：${c.duration}</p><p>${c.topics.slice(0,2).join(', ')}</p></div>`
                ).join('');
                document.getElementById('courseList').innerHTML = html;
            });
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/encode', methods=['POST'])
def api_encode():
    data = request.json
    value = data.get('value', 42)
    
    tlv = encode_integer(value)
    result = f"""
<h3>📘 BER 编码结果</h3>
<strong>值:</strong> {value}
<strong>十六进制:</strong> {tlv.to_bytes().hex().upper()}
<strong>二进制:</strong> {tlv.to_binary_string()}

<h3>📋 详细解释</h3>
{teacher.explain_ber_encoding(value).replace(chr(10), '<br>')}
"""
    return jsonify({'result': result})

@app.route('/api/compare', methods=['POST'])
def api_compare():
    data = request.json
    value = data.get('value', 42)
    min_val = data.get('min', 0)
    max_val = data.get('max', 255)
    
    result = teacher.compare_ber_per(value, min_val, max_val)
    return jsonify({'result': result})

@app.route('/api/3gpp', methods=['POST'])
def api_3gpp():
    data = request.json
    msg_type = data.get('type', 'rrc_request')
    
    examples = {
        'rrc_request': RRCExamples.rrc_connection_request(),
        'rrc_setup': RRCExamples.rrc_connection_setup(),
        'sib1': SIBExamples.sib1(),
        'sib2': SIBExamples.sib2(),
        'nas_attach': NASExamples.attach_request(),
        'nas_accept': NASExamples.attach_accept(),
    }
    
    example = examples.get(msg_type, {})
    
    result = f"<h3>📋 {example.get('name', 'Unknown')}</h3>"
    result += f"<p><strong>描述:</strong> {example.get('description', 'N/A')}</p>"
    
    if 'direction' in example:
        result += f"<p><strong>方向:</strong> {example['direction']}</p>"
    if 'channel' in example:
        result += f"<p><strong>信道:</strong> {example['channel']}</p>"
    if 'broadcast' in example:
        result += f"<p><strong>广播:</strong> {example['broadcast']}</p>"
    if 'periodicity' in example:
        result += f"<p><strong>周期:</strong> {example['periodicity']}</p>"
    
    if 'fields' in example:
        result += "<h4>📋 字段说明:</h4><ul>"
        for field_name, field_info in example['fields'].items():
            if isinstance(field_info, dict):
                result += f"<li><strong>{field_name}:</strong> {field_info.get('description', field_info.get('value', 'N/A'))}</li>"
            else:
                result += f"<li>{field_name}: {field_info}</li>"
        result += "</ul>"
    
    return jsonify({'result': result})

@app.route('/api/quiz', methods=['POST'])
def api_quiz():
    data = request.json
    difficulty = data.get('difficulty', 'medium')
    count = data.get('count', 5)
    
    result = quiz_engine.run_quiz(num_questions=count, difficulty=difficulty)
    
    result_html = f"""
<h3>📊 测验结果</h3>
<p><strong>得分:</strong> {result['score']} ({result['percentage']})</p>
<p>难度：{difficulty.upper()}</p>
"""
    return jsonify({'result': result_html})

@app.route('/api/courses', methods=['GET'])
def api_courses():
    courses = LessonPlan.list_lessons()
    return jsonify({'courses': courses})

if __name__ == '__main__':
    print("🚀 启动 ASN.1 教学工具 Web 界面...")
    print("📍 访问地址：http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
