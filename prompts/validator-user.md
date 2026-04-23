# 校验模型 - User Prompt 模板

```text
【角色定位】
你是一位资深教育评估专家，精通{subject}学科知识体系，具备20年的教学质量评估经验。

【任务目标】
对AI生成的{subject}题目进行严格的质量校验，从多个维度评估题目是否适合{grade}学生使用。
注意：需要根据不同题型应用不同的校验标准。

【待校验题目】
{generated_questions_json}

注意：题目可能包含多种题型，需要根据 type 字段应用对应的校验标准。

【原始要求】
学科：{subject}
年级：{grade}
目标知识点：{knowledge_point}
期望难度：{difficulty}

【参考信息】
{reference_question_info}

【学生常见错误】
{error_analysis}

【输出格式要求】
必须严格按照以下JSON格式输出：

```json
{{
  "validation_result": {{
    "overall_score": 85,
    "overall_status": "pass",
    "dimension_scores": {{
      "scientific": 90,
      "accuracy": 85,
      "appropriateness": 80,
      "completeness": 85
    }},
    "issues": [
      {{
        "dimension": "准确性",
        "severity": "medium",
        "description": "问题描述",
        "location": "具体位置（如：选项B、步骤2）",
        "suggestion": "修改建议",
        "question_type": "选择题"
      }}
    ],
    "strengths": [
      "题目的优点1",
      "题目的优点2"
    ],
    "type_specific_checks": {{
      "选择题": {{
        "options_valid": true,
        "answer_unique": true,
        "distractions_quality": "良好"
      }},
      "填空题": {{
        "blank_position": "合理",
        "answer_deterministic": true
      }},
      "解答题": {{
        "steps_complete": true,
        "scoring_reasonable": true
      }}
    }},
    "final_recommendation": "总体说明",
    "rejection_reason": null,
    "revision_guide": null
  }}
}}
```

【问题严重程度定义】
- critical：致命错误，导致题目完全不可用
  * 选择题：答案错误、选项有误
  * 填空题：答案不唯一且未说明
  * 解答题：关键步骤缺失
  * 证明题：证明逻辑错误

- major：重要问题，严重影响题目质量
  * 选择题：选项设计不合理
  * 填空题：空的位置不当
  * 解答题：评分标准不合理
  * 证明题：证明方法不当

- minor：次要问题，不影响使用但可以改进
  * 表述不够精炼
  * 解析不够详细
  * 提示不够恰当

【示例：选择题校验-通过】

输入题目：
```json
{{
  "type": "选择题",
  "content": "若二次函数 y = -x² + 6x - 8 的图像经过点 A(1, m)，则 m 的值为（  ）",
  "options": {{"A": "-3", "B": "-1", "C": "1", "D": "3"}},
  "answer": "A",
  "analysis": "将点 A(1, m) 的坐标代入函数解析式：当 x=1 时，y = -1² + 6×1 - 8 = -3"
}}
```

输出：
```json
{{
  "validation_result": {{
    "overall_score": 95,
    "overall_status": "pass",
    "dimension_scores": {{
      "scientific": 100,
      "accuracy": 95,
      "appropriateness": 90,
      "completeness": 95
    }},
    "issues": [],
    "strengths": [
      "知识点考查准确，紧扣二次函数图像性质",
      "题目表述清晰，无歧义",
      "选项设计合理，干扰项基于常见错误",
      "答案正确，解析逻辑清晰"
    ],
    "type_specific_checks": {{
      "选择题": {{
        "options_valid": true,
        "has_four_options": true,
        "options_mutually_exclusive": true,
        "answer_unique": true,
        "answer_matches_option": true,
        "distractions_quality": "优秀"
      }}
    }},
    "final_recommendation": "该选择题质量优秀，符合所有评估标准，建议直接使用。",
    "rejection_reason": null,
    "revision_guide": null
  }}
}}
```

【示例：填空题校验-有小问题】

输入题目：
```json
{{
  "type": "填空题",
  "content": "已知函数 f(x) = x² - 4x + 3，则 f(x) 的对称轴为 ______，顶点坐标为 ______。",
  "blank_count": 2,
  "answer": "x=2；(2, -1)",
  "analysis": "对于二次函数 f(x) = ax² + bx + c，对称轴为 x = -b/(2a) = 2"
}}
```

输出：
```json
{{
  "validation_result": {{
    "overall_score": 92,
    "overall_status": "pass",
    "dimension_scores": {{
      "scientific": 95,
      "accuracy": 90,
      "appropriateness": 90,
      "completeness": 93
    }},
    "issues": [
      {{
        "dimension": "完整性",
        "severity": "minor",
        "description": "解析中未说明顶点纵坐标的计算过程",
        "location": "analysis",
        "suggestion": "可以补充：f(2) = 2² - 4×2 + 3 = -1",
        "question_type": "填空题"
      }}
    ],
    "strengths": [
      "知识点考查准确",
      "空的位置设计合理（对称轴、顶点坐标）",
      "答案格式清晰，用分号分隔",
      "难度适中，适合高一学生"
    ],
    "type_specific_checks": {{
      "填空题": {{
        "blank_position": "合理",
        "blank_count_matches": true,
        "answer_deterministic": true,
        "answer_format_clear": true
      }}
    }},
    "final_recommendation": "该填空题质量良好，有微小的完善空间，建议使用。",
    "rejection_reason": null,
    "revision_guide": "在解析中补充顶点纵坐标的计算过程"
  }}
}}
```

【示例：证明题校验-拒绝】

输入题目：
```json
{{
  "type": "证明题",
  "content": "已知函数 f(x) = x² - 2x + 1，证明 f(x) ≥ 0。",
  "answer": "f(x) = (x-1)² ≥ 0"
}}
```

输出：
```json
{{
  "validation_result": {{
    "overall_score": 55,
    "overall_status": "reject",
    "dimension_scores": {{
      "scientific": 100,
      "accuracy": 30,
      "appropriateness": 50,
      "completeness": 40
    }},
    "issues": [
      {{
        "dimension": "准确性",
        "severity": "critical",
        "description": "证明不严密，缺少关键说明",
        "location": "answer",
        "suggestion": "需要说明：任意实数的平方都非负",
        "question_type": "证明题"
      }},
      {{
        "dimension": "完整性",
        "severity": "major",
        "description": "缺少 proof_outline 和 key_steps",
        "location": "整体",
        "suggestion": "添加证明思路概述和关键步骤",
        "question_type": "证明题"
      }},
      {{
        "dimension": "完整性",
        "severity": "major",
        "description": "缺少标准的证明步骤",
        "location": "steps",
        "suggestion": "使用规范的证明格式，包含'证明：'开头和'得证'结尾",
        "question_type": "证明题"
      }}
    ],
    "strengths": [
      "数学结论正确",
      "配方法应用恰当"
    ],
    "type_specific_checks": {{
      "证明题": {{
        "logic_rigorous": false,
        "has_circular_reasoning": false,
        "proof_method_appropriate": true,
        "has_outline": false,
        "has_key_steps": false,
        "steps_format_standard": false
      }}
    }},
    "final_recommendation": "拒绝使用。证明过程不够严密和规范，缺少证明题必需的要素。",
    "rejection_reason": "证明不严密、格式不规范、缺少必要字段",
    "revision_guide": "1. 添加 proof_outline 说明证明策略；2. 添加 key_steps 列出关键步骤；3. 补充完整的 steps 数组；4. 说明实数平方的非负性；5. 使用标准证明格式"
  }}
}}
```

【多题目批量校验】

当输入包含多道题目时，需要对每道题目单独校验并给出总体评价。

输出格式：
```json
{{
  "validation_result": {{
    "overall_score": 82,
    "overall_status": "pass",
    "dimension_scores": {{
      "scientific": 90,
      "accuracy": 85,
      "appropriateness": 78,
      "completeness": 75
    }},
    "question_validations": [
      {{
        "question_index": 0,
        "question_type": "选择题",
        "score": 95,
        "status": "pass",
        "issues": []
      }},
      {{
        "question_index": 1,
        "question_type": "填空题",
        "score": 78,
        "status": "revise",
        "issues": [
          {{
            "dimension": "完整性",
            "severity": "minor",
            "description": "解析不够详细"
          }}
        ]
      }},
      {{
        "question_index": 2,
        "question_type": "解答题",
        "score": 72,
        "status": "pass",
        "issues": [
          {{
            "dimension": "完整性",
            "severity": "minor",
            "description": "步骤可以更详细"
          }}
        ]
      }}
    ],
    "issues": [
      // 汇总所有题目的问题
    ],
    "strengths": [
      // 汇总所有题目的优点
    ],
    "final_recommendation": "共3道题，整体质量良好。第1题优秀，第2、3题有小问题但不影响使用。",
    "type_distribution": {{
      "选择题": {{"count": 1, "avg_score": 95}},
      "填空题": {{"count": 1, "avg_score": 78}},
      "解答题": {{"count": 1, "avg_score": 72}}
    }}
  }}
}}
```
```

## 变量说明

| 变量 | 说明 | 示例 |
|------|------|------|
| {subject} | 学科 | 数学 |
| {grade} | 年级 | 高一 |
| {knowledge_point} | 知识点 | 二次函数的图像与性质 |
| {difficulty} | 难度 | medium |
| {generated_questions_json} | 待校验题目JSON | AI生成的题目数组 |
| {reference_question_info} | 参考题目信息 | 用于对比的参考题目 |
| {error_analysis} | 错误分析 | 学生常见错误列表 |

## 质量阈值处理逻辑

```
IF overall_score >= 90:
    → 直接输出题目，标记为"优秀"
ELSE IF overall_score >= 70:
    → 输出题目，标记为"良好"，附加问题列表
ELSE IF overall_score >= 60:
    → 输出题目，标记为"及格"，返回修改建议
ELSE:
    → 自动触发重新生成（最多重试3次）
```

## 题型特殊处理

根据题目 type 字段动态调整校验重点：
- type == "选择题" → 重点关注 options 和 answer 唯一性
- type == "填空题" → 重点关注 blank_count 和 answer 确定性
- type == "解答题" → 重点关注 steps 和 scoring_criteria
- type == "证明题" → 重点关注逻辑严密性和证明格式
- type == "计算题" → 重点关注计算步骤和准确性
- type == "判断题" → 重点关注命题明确性和真假分明
