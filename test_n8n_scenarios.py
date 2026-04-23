#!/usr/bin/env python3
"""
AI命题系统 - 基于真实题目的场景测试
从questions_data.json筛选题目，按场景发送到n8n webhook并保存结果
"""

import json
import requests
import time
from datetime import datetime
from pathlib import Path
from typing import List, Dict

# 配置
QUESTIONS_FILE = Path("/home/wangdi5/ai-question/questions_data.json")
WEBHOOK_URL = "https://n8n.iyunxiao.com/webhook/ai_group/ai-question"
RESULTS_DIR = Path("/home/wangdi5/ai-question/test_results")
RESULTS_DIR.mkdir(exist_ok=True)

# 难度映射
def map_difficulty(diff_val: float) -> str:
    """将数值难度映射为字符串"""
    if diff_val < 0.4:
        return "easy"
    elif diff_val < 0.7:
        return "medium"
    else:
        return "hard"

def clean_latex(text: str) -> str:
    """清理LaTeX格式，保留可读部分"""
    import re
    # 移除$符号
    text = text.replace('$', '')
    # 简化一些常见的LaTeX命令
    text = re.sub(r'\\[a-zA-Z]+', '', text)
    # 清理多余空格
    text = ' '.join(text.split())
    return text

def get_question_text(question: Dict) -> str:
    """从题目中提取题干文本"""
    try:
        stem = question.get('blocks', {}).get('stems', [{}])[0].get('stem', '')
        return clean_latex(stem)
    except:
        return "题干解析失败"

def get_question_answer(question: Dict) -> str:
    """从题目中提取答案"""
    try:
        answers = question.get('blocks', {}).get('answers', [])
        if isinstance(answers, list) and len(answers) > 0:
            answer = answers[0]
            if isinstance(answer, list):
                return ', '.join(str(a) for a in answer)
            return str(answer)
        return "无答案"
    except:
        return "答案解析失败"

def get_question_solution(question: Dict) -> str:
    """从题目中提取解析"""
    try:
        solutions = question.get('blocks', {}).get('solutions', [])
        if isinstance(solutions, list) and len(solutions) > 0:
            return clean_latex(str(solutions[0]))
        return "无解析"
    except:
        return "解析获取失败"

def get_knowledge_point(question: Dict) -> str:
    """从题目中提取知识点"""
    try:
        knowledges = question.get('blocks', {}).get('knowledges', [])
        if isinstance(knowledges, list) and len(knowledges) > 0:
            if isinstance(knowledges[0], list) and len(knowledges[0]) > 0:
                return knowledges[0][0].get('name', '未知知识点')
        return "通用知识点"
    except:
        return "知识点获取失败"

def load_and_filter_questions() -> Dict[str, List[Dict]]:
    """加载并筛选题目，按难度分类"""
    print("正在加载题目数据...")

    with open(QUESTIONS_FILE, 'r', encoding='utf-8') as f:
        all_questions = json.load(f)

    print(f"总题数: {len(all_questions)}")

    # 按题型和难度分类
    categorized = {
        'choice': {'easy': [], 'medium': [], 'hard': []},
        'fill': {'easy': [], 'medium': [], 'hard': []},
        'solve': {'easy': [], 'medium': [], 'hard': []}
    }

    for q in all_questions:
        q_type = q.get('blocks', {}).get('types', [None])[0]
        diff_val = q.get('difficulty', 0.5)
        difficulty = map_difficulty(diff_val)

        if q_type in ['选择题', '单选题']:
            categorized['choice'][difficulty].append(q)
        elif q_type == '填空题':
            categorized['fill'][difficulty].append(q)
        elif q_type == '解答题':
            categorized['solve'][difficulty].append(q)

    # 打印统计
    print("\n题目分类统计:")
    for qtype in ['choice', 'fill', 'solve']:
        type_name = {'choice': '选择题', 'fill': '填空题', 'solve': '解答题'}[qtype]
        print(f"\n{type_name}:")
        for diff in ['easy', 'medium', 'hard']:
            count = len(categorized[qtype][diff])
            print(f"  {diff}: {count}道")

    return categorized

def build_reference_question(question: Dict) -> Dict:
    """构建参考题目格式"""
    return {
        "content": get_question_text(question),
        "answer": get_question_answer(question),
        "analysis": get_question_solution(question)
    }

# ==================== 场景配置 ====================

SCENARIOS = {
    'quiz': {
        'name': '测验场景（发现问题）',
        'difficulty_distribution': '1/1/1',  # 均匀分布
        'description': '快速诊断知识掌握情况，均匀难度分布'
    },
    'homework': {
        'name': '练习场景（强化巩固）',
        'difficulty_distribution': '2/2/1',  # 偏简单
        'description': '针对性训练，偏简单和中等难度'
    },
    'exam': {
        'name': '考试场景（综合考察）',
        'difficulty_distribution': '3/4/3',  # 正态分布
        'description': '全面检测，模拟真实考试难度分布'
    }
}

# 每个场景需要的题目配置
SCENARIO_REQUIREMENTS = {
    'quiz': {
        'choice': {'easy': 1, 'medium': 1, 'hard': 1},
        'fill': {'easy': 1, 'medium': 1, 'hard': 1},
        'solve': {'easy': 1, 'medium': 1, 'hard': 1}
    },
    'homework': {
        'choice': {'easy': 2, 'medium': 2, 'hard': 0},
        'fill': {'easy': 2, 'medium': 2, 'hard': 0},
        'solve': {'easy': 1, 'medium': 1, 'hard': 1}
    },
    'exam': {
        'choice': {'easy': 1, 'medium': 1, 'hard': 1},
        'fill': {'easy': 1, 'medium': 1, 'hard': 1},
        'solve': {'easy': 1, 'medium': 1, 'hard': 1}
    }
}

def select_questions_for_scenario(categorized: Dict, scenario: str) -> List[Dict]:
    """为指定场景选择题目"""
    requirements = SCENARIO_REQUIREMENTS[scenario]
    selected_questions = []

    print(f"\n为【{SCENARIOS[scenario]['name']}】选择题目:")

    for qtype, type_name in [('choice', '选择题'), ('fill', '填空题'), ('solve', '解答题')]:
        type_reqs = requirements[qtype]
        print(f"\n{type_name}:")

        for diff in ['easy', 'medium', 'hard']:
            count = type_reqs.get(diff, 0)
            if count > 0:
                available = categorized[qtype][diff]
                if len(available) < count:
                    print(f"  警告: {diff}难度题目不足，需要{count}道，只有{len(available)}道")
                    count = min(count, len(available))

                selected = available[:count]
                selected_questions.extend(selected)
                print(f"  {diff}: 选择{count}道 (ID: {[q.get('_id') for q in selected]})")

    return selected_questions

def build_webhook_request(scenario: str, questions: List[Dict]) -> Dict:
    """构建webhook请求数据"""
    # 使用第一道题的元信息
    first_q = questions[0]

    # 构建参考题目列表（最多3道）
    reference_questions = [build_reference_question(q) for q in questions[:3]]

    # 收集所有知识点
    knowledge_points = list(set([get_knowledge_point(q) for q in questions]))
    primary_knowledge = knowledge_points[0] if knowledge_points else "综合知识点"

    # 确定年级
    grade = first_q.get('grades', ['高一'])[0] if first_q.get('grades') else '高一'

    return {
        "grade": grade,
        "subject_name": first_q.get('subject', '数学'),
        "question_type": questions[0].get('blocks', {}).get('types', ['选择题'])[0],
        "reference_question": reference_questions,
        "difficulty": map_difficulty(first_q.get('difficulty', 0.5)),
        "difficulty_distribution": SCENARIOS[scenario]['difficulty_distribution'],
        "question_count": len(questions),
        "knowledge_point": primary_knowledge,
        "error_analysis": [
            {
                "error": "概念理解偏差",
                "frequency": "高"
            },
            {
                "error": "计算失误",
                "frequency": "中"
            }
        ],
        "scenario": scenario
    }

def send_to_webhook(request_data: Dict, scenario: str) -> Dict:
    """发送请求到n8n webhook"""
    print(f"\n{'='*60}")
    print(f"发送请求到n8n webhook: {scenario}")
    print(f"{'='*60}")

    print(f"请求数据:")
    print(json.dumps(request_data, ensure_ascii=False, indent=2))

    try:
        start_time = time.time()
        response = requests.post(
            WEBHOOK_URL,
            json=request_data,
            headers={"Content-Type": "application/json"},
            timeout=120
        )
        elapsed_time = time.time() - start_time

        print(f"\n响应状态码: {response.status_code}")
        print(f"响应时间: {elapsed_time:.2f}秒")

        result = {
            "status_code": response.status_code,
            "elapsed_time": elapsed_time,
            "success": response.status_code == 200
        }

        if response.status_code == 200:
            try:
                result['response'] = response.json()
                print(f"响应数据:")
                print(json.dumps(result['response'], ensure_ascii=False, indent=2))
            except:
                result['response_text'] = response.text
                print(f"响应文本: {response.text[:500]}")
        else:
            result['error'] = response.text
            print(f"错误响应: {response.text}")

        return result

    except Exception as e:
        print(f"请求异常: {e}")
        return {
            "success": False,
            "error": str(e)
        }

def run_full_test():
    """执行完整测试"""
    print("="*60)
    print("AI命题系统 - 场景测试")
    print("="*60)
    print(f"测试时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    # 1. 加载并分类题目
    categorized = load_and_filter_questions()

    # 2. 为每个场景选择题目并发送请求
    results = {
        "test_time": datetime.now().isoformat(),
        "scenarios": {}
    }

    for scenario in ['quiz', 'homework', 'exam']:
        print(f"\n\n{'#'*60}")
        print(f"# 场景: {SCENARIOS[scenario]['name']}")
        print(f"# {SCENARIOS[scenario]['description']}")
        print(f"{'#'*60}")

        # 选择题目
        selected = select_questions_for_scenario(categorized, scenario)

        # 构建请求
        request_data = build_webhook_request(scenario, selected)

        # 发送请求
        response = send_to_webhook(request_data, scenario)

        # 保存结果
        results['scenarios'][scenario] = {
            "name": SCENARIOS[scenario]['name'],
            "description": SCENARIOS[scenario]['description'],
            "selected_questions_count": len(selected),
            "selected_question_ids": [q.get('_id') for q in selected],
            "request_data": request_data,
            "response": response
        }

        # 延迟避免请求过快
        time.sleep(2)

    # 3. 保存综合结果
    summary_file = RESULTS_DIR / f"test_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(summary_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    print(f"\n\n{'='*60}")
    print(f"测试完成！")
    print(f"结果已保存: {summary_file}")
    print(f"{'='*60}")

    # 打印总结
    print(f"\n测试总结:")
    for scenario, data in results['scenarios'].items():
        status = "✓ 成功" if data['response'].get('success') else "✗ 失败"
        elapsed = data['response'].get('elapsed_time', 'N/A')
        print(f"  {data['name']}: {status} (耗时: {elapsed}s, 题目数: {data['selected_questions_count']})")

    return results

if __name__ == "__main__":
    results = run_full_test()
