#!/usr/bin/env python3
"""
AI命题系统 - 三种场景测试脚本
基于策略差异表设计测试用例，保存结果用于可视化
"""

import json
import requests
import time
from datetime import datetime
from pathlib import Path

# 配置
WEBHOOK_URL = "https://n8n.iyunxiao.com/webhook/ai_group/ai-question"
RESULTS_DIR = Path("/home/wangdi5/ai-question/test_results")

# 创建结果目录
RESULTS_DIR.mkdir(exist_ok=True)

# ==================== 测试用例定义 ====================

TEST_CASES = {
    "quiz": {
        "name": "测验场景（发现问题）",
        "description": "快速诊断知识掌握情况，发现薄弱环节",
        "strategy": {
            "教学目的": "均匀难度分布，每知识点简单/中等/较难各1题",
            "题型配比": "选择题+填空题为主",
            "知识点": "最多5个，每点3题，上限15题",
            "错因关注": "高 - 优先生成暴露常见错误的题目",
            "答案解析": "答案+简要解析"
        },
        "test_data": {
            "grade": "高一",
            "subject_name": "数学",
            "question_type": "选择题",
            "reference_question": [
                {
                    "content": "已知函数 f(x) = x² - 4x + 3，求函数的对称轴和顶点坐标",
                    "answer": "x=2, (2,-1)",
                    "analysis": "使用顶点坐标公式或配方法"
                }
            ],
            "difficulty": "medium",
            "difficulty_distribution": "1/3/1",  # 均匀分布：简单33%、中等33%、较难33%
            "question_count": 9,  # 3个知识点×3题=9题
            "knowledge_point": "二次函数",
            "error_analysis": [
                {
                    "error": "顶点坐标公式记忆错误",
                    "frequency": "高"
                },
                {
                    "error": "对称轴与顶点坐标关系混淆",
                    "frequency": "中"
                }
            ],
            "scenario": "quiz"
        }
    },

    "homework": {
        "name": "练习场景（强化巩固）",
        "description": "针对已学知识反复训练，巩固薄弱点",
        "strategy": {
            "教学目的": "偏简单和中等，以巩固为主",
            "题型配比": "题型灵活，按知识点特性匹配",
            "知识点": "最多5个，每点3-6题深度训练",
            "错因关注": "最高 - 直接针对错因设计专项训练题",
            "答案解析": "详细解析，包含解题思路和易错提醒"
        },
        "test_data": {
            "grade": "高二",
            "subject_name": "数学",
            "question_type": "填空题",
            "reference_question": [
                {
                    "content": "已知数列 {an} 中，a1=1，an+1 = an + 2n，求an的通项公式",
                    "answer": "an = n² - n + 1",
                    "analysis": "利用累加法：an = a1 + Σ(2i) = 1 + n(n-1) = n² - n + 1"
                }
            ],
            "difficulty": "easy",
            "difficulty_distribution": "2/2/1",  # 偏简单：简单40%、中等40%、较难20%
            "question_count": 12,  # 3个知识点×4题=12题（深度训练）
            "knowledge_point": "数列求通项",
            "error_analysis": [
                {
                    "error": "累加法计算错误",
                    "frequency": "高"
                },
                {
                    "error": "初始项遗漏验证",
                    "frequency": "高"
                }
            ],
            "scenario": "homework"
        }
    },

    "exam": {
        "name": "考试场景（综合考察）",
        "description": "全面检测阶段学习成果，综合评估能力",
        "strategy": {
            "教学目的": "正态分布，模拟真实考试",
            "题型配比": "标准卷结构：选择题+填空题+解答题",
            "知识点": "数量不限，每点1-2题广覆盖",
            "错因关注": "中 - 错因作为命题参考而非主导",
            "答案解析": "标准答案和评分标准"
        },
        "test_data": {
            "grade": "高三",
            "subject_name": "数学",
            "question_type": "解答题",
            "reference_question": [
                {
                    "content": "已知椭圆C: x²/a² + y²/b² = 1 (a>b>0)的离心率为1/2，短轴一个端点到两个焦点的距离为2。（1）求椭圆C的方程；（2）过点F(1,0)作直线l交椭圆于A、B两点，求三角形AOB面积的最大值",
                    "answer": "（1）x²/4 + y²/3 = 1；（2）最大值为√3",
                    "analysis": "（1）由e=c/a=1/2及2a=2得a=2, b=√3；（2）设直线方程，联立椭圆方程，利用弦长公式和面积公式求解"
                }
            ],
            "difficulty": "hard",
            "difficulty_distribution": "3/4/3",  # 正态分布：简单30%、中等40%、较难30%
            "question_count": 10,  # 广覆盖：多个知识点，每点1-2题
            "knowledge_point": "圆锥曲线综合问题",
            "error_analysis": [
                {
                    "error": "联立方程求解错误",
                    "frequency": "中"
                }
            ],
            "scenario": "exam"
        }
    }
}

# ==================== 测试执行函数 ====================

def send_request(test_id: str, test_data: dict) -> dict:
    """发送请求到n8n webhook"""
    print(f"\n{'='*60}")
    print(f"测试场景: {test_id}")
    print(f"{'='*60}")

    print(f"请求数据:")
    print(json.dumps(test_data, ensure_ascii=False, indent=2))

    try:
        start_time = time.time()
        response = requests.post(
            WEBHOOK_URL,
            json=test_data,
            headers={"Content-Type": "application/json"},
            timeout=60
        )
        elapsed_time = time.time() - start_time

        print(f"\n响应状态码: {response.status_code}")
        print(f"响应时间: {elapsed_time:.2f}秒")

        if response.status_code == 200:
            result = response.json()
            print(f"响应数据:")
            print(json.dumps(result, ensure_ascii=False, indent=2))
            return {
                "success": True,
                "status_code": response.status_code,
                "elapsed_time": elapsed_time,
                "response": result
            }
        else:
            print(f"错误响应: {response.text}")
            return {
                "success": False,
                "status_code": response.status_code,
                "elapsed_time": elapsed_time,
                "error": response.text
            }
    except Exception as e:
        print(f"请求异常: {e}")
        return {
            "success": False,
            "error": str(e)
        }

def run_test_suite():
    """执行完整的测试套件"""
    print("\n" + "="*60)
    print("AI命题系统 - 场景策略测试")
    print("="*60)
    print(f"测试时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    results = {
        "test_time": datetime.now().isoformat(),
        "total_tests": len(TEST_CASES),
        "results": {}
    }

    # 遍历所有测试用例
    for test_id, test_case in TEST_CASES.items():
        print(f"\n\n{'#'*60}")
        print(f"# {test_case['name']}")
        print(f"# {test_case['description']}")
        print(f"{'#'*60}")

        print("\n策略验证:")
        for key, value in test_case['strategy'].items():
            print(f"  • {key}: {value}")

        # 发送请求
        result = send_request(test_id, test_case['test_data'])

        # 保存结果
        results['results'][test_id] = {
            "name": test_case['name'],
            "description": test_case['description'],
            "strategy": test_case['strategy'],
            "request_data": test_case['test_data'],
            "test_result": result
        }

        # 短暂延迟，避免请求过快
        time.sleep(1)

    # 保存综合测试结果
    save_summary(results)

    return results

def save_summary(results: dict):
    """保存测试总结"""
    summary_file = RESULTS_DIR / f"test_summary_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

    with open(summary_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    print(f"\n\n{'='*60}")
    print(f"测试总结已保存: {summary_file}")
    print(f"{'='*60}")

    # 打印统计信息
    success_count = sum(1 for r in results['results'].values() if r['test_result'].get('success'))
    print(f"\n测试统计:")
    print(f"  总测试数: {results['total_tests']}")
    print(f"  成功数: {success_count}")
    print(f"  失败数: {results['total_tests'] - success_count}")

    # 详细结果
    for test_id, result in results['results'].items():
        status = "✓ 成功" if result['test_result'].get('success') else "✗ 失败"
        elapsed = result['test_result'].get('elapsed_time', 'N/A')
        print(f"  {result['name']}: {status} (耗时: {elapsed}s)")

# ==================== 主程序 ====================

if __name__ == "__main__":
    # 执行测试
    results = run_test_suite()

    # 生成可视化报告（后续实现）
    print("\n提示: 可视化报告生成功能将在后续实现")
    print("测试数据已保存，可用于产品团队展示")
