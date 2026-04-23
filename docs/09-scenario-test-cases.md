# 三种场景测试用例

## 测试用例 1：测验场景（Quiz - 发现问题）

### 场景描述
教师想知道学生对"二次函数"这一章节的掌握情况，需要一份能快速诊断薄弱点的测验。

### 请求示例
```json
{
  "subject": "数学",
  "grade": "高一",
  "knowledge_point": "二次函数",
  "scenario": "quiz",
  "scenario_config": {
    "purpose": "diagnostic",
    "difficulty_distribution": {
      "easy": 0.3,
      "medium": 0.5,
      "hard": 0.2
    },
    "focus_points": [
      "二次函数概念",
      "开口方向与系数",
      "对称轴公式",
      "顶点坐标",
      "图像平移"
    ],
    "diagnostic_granularity": "fine"
  },
  "error_analysis": [
    {
      "error_type": "概念错误",
      "description": "混淆开口方向与二次项系数符号"
    },
    {
      "error_type": "公式错误",
      "description": "对称轴公式记忆错误"
    },
    {
      "error_type": "计算错误",
      "description": "顶点坐标计算时符号出错"
    }
  ]
}
```

### 预期响应（选择题示例）
```json
{
  "success": true,
  "data": {
    "questions": [
      {
        "id": "q_quiz_001",
        "type": "选择题",
        "difficulty": "easy",
        "content": "对于二次函数 y = -2x² + 4x - 1，下列说法正确的是（  ）",
        "options": {
          "A": "开口向上，对称轴为 x = 1",
          "B": "开口向上，对称轴为 x = -1",
          "C": "开口向下，对称轴为 x = 1",
          "D": "开口向下，对称轴为 x = -1"
        },
        "answer": "C",
        "analysis": "因为 a = -2 < 0，所以开口向下；对称轴 x = -b/(2a) = -4/(2×(-2)) = 1",
        "diagnostic_info": {
          "target_ability": "开口方向判断和对称轴公式应用",
          "wrong_options_mapping": {
            "A": "开口方向判断错误",
            "B": "开口方向和对称轴都错误",
            "C": "正确",
            "D": "对称轴公式应用错误"
          },
          "weakness_indicator": {
            "选A": "开口方向与系数关系理解有误",
            "选B": "二次函数基础概念薄弱",
            "选D": "对称轴公式记忆不牢"
          }
        }
      },
      {
        "id": "q_quiz_002",
        "type": "判断题",
        "difficulty": "medium",
        "content": "二次函数 y = ax² + bx + c（a≠0）的顶点坐标为 (-b/(2a), (4ac-b²)/(4a))",
        "answer": "正确",
        "analysis": "这是二次函数顶点坐标公式的正确表述",
        "diagnostic_info": {
          "target_ability": "顶点坐标公式记忆",
          "weakness_indicator": {
            "答错": "顶点坐标公式掌握不准确"
          }
        }
      }
    ],
    "metadata": {
      "scenario": "quiz",
      "diagnostic_coverage": [
        "开口方向判断",
        "对称轴公式",
        "顶点坐标公式",
        "函数图像性质"
      ]
    }
  }
}
```

### cURL 测试命令
```bash
curl -X POST https://n8n.iyunxiao.com/webhook/ai_group/ai-question \
  -H "Content-Type: application/json" \
  -d '{
    "subject": "数学",
    "grade": "高一",
    "knowledge_point": "二次函数",
    "scenario": "quiz",
    "scenario_config": {
      "purpose": "diagnostic",
      "focus_points": ["开口方向", "对称轴", "顶点坐标"]
    }
  }'
```

---

## 测试用例 2：练习场景（Practice - 强化巩固）

### 场景描述
发现学生对"顶点坐标求解"掌握不牢，需要生成针对该知识点的强化练习。

### 请求示例
```json
{
  "subject": "数学",
  "grade": "高一",
  "knowledge_point": "二次函数顶点坐标求解",
  "scenario": "practice",
  "scenario_config": {
    "practice_mode": "intensive",
    "target_skill": "顶点坐标公式应用",
    "intensity": "high",
    "progression": "easy_to_hard",
    "variations": [
      "标准形式 y=ax²+bx+c",
      "配方后形式",
      "已知顶点求系数",
      "应用题形式"
    ],
    "retry_count": 3
  },
  "error_analysis": [
    {
      "error_type": "公式错误",
      "description": "顶点坐标公式记错，混淆 h = -b/(2a)"
    },
    {
      "error_type": "计算错误",
      "description": "代入计算时符号出错"
    }
  ]
}
```

### 预期响应（练习题示例）
```json
{
  "success": true,
  "data": {
    "questions": [
      {
        "id": "q_practice_001",
        "type": "填空题",
        "difficulty": "easy",
        "content": "二次函数 y = x² - 6x + 5 的顶点坐标是（       ）。",
        "blank_count": 1,
        "answer": "(3, -4)",
        "practice_info": {
          "target_skill": "顶点坐标公式应用",
          "variation_type": "标准形式",
          "difficulty_level": 1,
          "sequence_number": 1,
          "hints": [
            "提示：a=1, b=-6, c=5",
            "对称轴 x = -b/(2a) = ?",
            "将 x 值代入求 y"
          ]
        }
      },
      {
        "id": "q_practice_002",
        "type": "填空题",
        "difficulty": "easy",
        "content": "二次函数 y = 2x² - 8x + 3 的顶点坐标是（       ）。",
        "blank_count": 1,
        "answer": "(2, -5)",
        "practice_info": {
          "target_skill": "顶点坐标公式应用",
          "variation_type": "标准形式",
          "difficulty_level": 2,
          "sequence_number": 2,
          "hints": [
            "提示：a=2, b=-8, c=3",
            "注意系数是2不是1"
          ]
        }
      },
      {
        "id": "q_practice_003",
        "type": "计算题",
        "difficulty": "medium",
        "content": "求二次函数 y = -x² + 4x - 7 的顶点坐标。",
        "steps": [
          "确定 a、b、c 的值",
          "使用顶点坐标公式",
          "计算并得出结果"
        ],
        "scoring_criteria": {
          "identify_params": {"score": 2, "description": "正确识别a、b、c"},
          "apply_formula": {"score": 4, "description": "正确应用公式"},
          "calculate": {"score": 2, "description": "计算正确"},
          "total": 8
        },
        "answer": "(2, -3)",
        "practice_info": {
          "target_skill": "顶点坐标公式应用",
          "variation_type": "标准形式",
          "difficulty_level": 3,
          "sequence_number": 3
        }
      },
      {
        "id": "q_practice_004",
        "type": "选择题",
        "difficulty": "medium",
        "content": "若二次函数 y = ax² + bx + c 的顶点坐标是 (-1, 2)，则下列正确的是（  ）",
        "options": {
          "A": "-b/(2a) = 2",
          "B": "-b/(2a) = -1",
          "C": "(4ac-b²)/(4a) = -1",
          "D": "b²-4ac = 2"
        },
        "answer": "B",
        "practice_info": {
          "target_skill": "顶点坐标公式理解",
          "variation_type": "逆用公式",
          "difficulty_level": 4,
          "sequence_number": 4,
          "trap_points": [
            "选项A混淆了横纵坐标",
            "选项C符号错误",
            "选项D完全无关"
          ]
        }
      }
    ],
    "metadata": {
      "scenario": "practice",
      "practice_summary": {
        "total_questions": 4,
        "target_skill": "顶点坐标公式应用",
        "difficulty_progression": [1, 2, 3, 4],
        "variations_covered": ["标准形式", "逆用公式"]
      }
    }
  }
}
```

### cURL 测试命令
```bash
curl -X POST https://n8n.iyunxiao.com/webhook/ai_group/ai-question \
  -H "Content-Type: application/json" \
  -d '{
    "subject": "数学",
    "grade": "高一",
    "knowledge_point": "二次函数顶点坐标求解",
    "scenario": "practice",
    "scenario_config": {
      "practice_mode": "intensive",
      "target_skill": "顶点坐标公式应用",
      "intensity": "high"
    }
  }'
```

---

## 测试用例 3：考试场景（Exam - 综合考察）

### 场景描述
需要一份"二次函数"单元测试卷，满分150分，考试时间120分钟，全面检验学习效果。

### 请求示例
```json
{
  "subject": "数学",
  "grade": "高一",
  "knowledge_point": "二次函数全章",
  "scenario": "exam",
  "scenario_config": {
    "exam_type": "unit_test",
    "total_score": 150,
    "time_limit": 120,
    "difficulty_distribution": {
      "easy": 0.3,
      "medium": 0.5,
      "hard": 0.2
    },
    "knowledge_coverage": [
      "二次函数概念",
      "二次函数图像",
      "二次函数性质",
      "二次函数应用"
    ],
    "cognitive_levels": {
      "memory": 0.2,
      "understanding": 0.3,
      "application": 0.3,
      "synthesis": 0.2
    }
  },
  "question_config": [
    {"type": "选择题", "count": 8, "difficulty": "easy", "score": 4},
    {"type": "选择题", "count": 6, "difficulty": "medium", "score": 4},
    {"type": "选择题", "count": 2, "difficulty": "hard", "score": 4},
    {"type": "填空题", "count": 4, "difficulty": "easy", "score": 4},
    {"type": "填空题", "count": 3, "difficulty": "medium", "score": 4},
    {"type": "填空题", "count": 1, "difficulty": "hard", "score": 4},
    {"type": "解答题", "count": 2, "difficulty": "medium", "score": 10},
    {"type": "解答题", "count": 2, "difficulty": "hard", "score": 12}
  ]
}
```

### 预期响应（考试题示例）
```json
{
  "success": true,
  "data": {
    "questions": [
      {
        "id": "q_exam_001",
        "type": "选择题",
        "difficulty": "easy",
        "score": 4,
        "content": "二次函数 y = -3x² + 6x - 1 的开口方向和对称轴分别是（  ）",
        "options": {
          "A": "向上，x = 1",
          "B": "向上，x = -1",
          "C": "向下，x = 1",
          "D": "向下，x = -1"
        },
        "answer": "C",
        "exam_info": {
          "expected_time_minutes": 2,
          "expected_score_rate": 0.85,
          "knowledge_point": "二次函数图像性质",
          "cognitive_level": "understanding",
          "discrimination_index": 0.3
        }
      },
      {
        "id": "q_exam_015",
        "type": "解答题",
        "difficulty": "hard",
        "score": 12,
        "content": "已知二次函数 f(x) = x² - 2mx + m² + 2\n（1）求函数图像的对称轴和顶点坐标（用含 m 的式子表示）；\n（2）若函数图像与 x 轴有交点，求 m 的取值范围；\n（3）当 m = 2 时，求函数图像与 x 轴的交点坐标，并求出图像与 x 轴围成的封闭图形面积。",
        "steps": [
          "（1）对称轴：x = m，顶点：(m, 2)",
          "（2）判别式 Δ = 4m² - 4(m²+2) = -8 < 0，无实数交点",
          "（3）m=2 时，f(x) = x² - 4x + 6，Δ = 16-24 = -8 < 0，无交点"
        ],
        "scoring_criteria": {
          "part1_method": {"score": 2, "description": "正确使用公式"},
          "part1_result": {"score": 2, "description": "结果正确"},
          "part2_analysis": {"score": 3, "description": "判别式分析"},
          "part2_conclusion": {"score": 1, "description": "结论正确"},
          "part3_substitute": {"score": 2, "description": "代入m=2"},
          "part3_solve": {"score": 2, "description": "求解交点"},
          "total": 12
        },
        "answer": "（1）对称轴 x=m，顶点(m,2)；（2）无实数m使图像与x轴有交点；（3）无交点，无法计算面积",
        "exam_info": {
          "expected_time_minutes": 12,
          "expected_score_rate": 0.45,
          "knowledge_point": "二次函数综合应用",
          "cognitive_level": "synthesis",
          "discrimination_index": 0.7
        }
      }
    ],
    "metadata": {
      "scenario": "exam",
      "exam_summary": {
        "total_score": 150,
        "question_count": 26,
        "time_limit": 120,
        "difficulty_distribution": {
          "easy": 45,
          "medium": 75,
          "hard": 30
        },
        "type_distribution": {
          "选择题": 16,
          "填空题": 8,
          "解答题": 2
        },
        "knowledge_coverage": [
          "概念与图像",
          "性质与公式",
          "综合应用"
        ]
      }
    }
  }
}
```

### cURL 测试命令
```bash
curl -X POST https://n8n.iyunxiao.com/webhook/ai_group/ai-question \
  -H "Content-Type: application/json" \
  -d '{
    "subject": "数学",
    "grade": "高一",
    "knowledge_point": "二次函数全章",
    "scenario": "exam",
    "scenario_config": {
      "exam_type": "unit_test",
      "total_score": 150,
      "time_limit": 120
    },
    "question_config": [
      {"type": "选择题", "count": 8, "difficulty": "easy"},
      {"type": "选择题", "count": 6, "difficulty": "medium"},
      {"type": "解答题", "count": 2, "difficulty": "hard", "score": 12}
    ]
  }'
```

---

## 场景对比测试

### 同一知识点、不同场景的请求对比

```json
// 测验场景：快速诊断
{
  "knowledge_point": "二次函数顶点坐标",
  "scenario": "quiz",
  "question_config": [
    {"type": "选择题", "count": 3},
    {"type": "判断题", "count": 2}
  ]
  // 输出：5道题，每题诊断不同错误类型
}

// 练习场景：强化训练
{
  "knowledge_point": "二次函数顶点坐标",
  "scenario": "practice",
  "question_config": [
    {"type": "填空题", "count": 5},
    {"type": "计算题", "count": 5}
  ]
  // 输出：10道相似但有变化的题目
}

// 考试场景：综合考察
{
  "knowledge_point": "二次函数",
  "scenario": "exam",
  "question_config": [
    {"type": "选择题", "count": 3},
    {"type": "填空题", "count": 2},
    {"type": "解答题", "count": 1}
  ]
  // 输出：6道覆盖不同认知层次的题目
}
```

---

## 验证检查清单

### 测验场景（Quiz）
- [ ] 题目数量适中（10-20题）
- [ ] 题型以选择/判断为主
- [ ] 难度有明显梯度
- [ ] 每题有 diagnostic_info
- [ ] 干扰项能暴露常见错误
- [ ] weakness_indicator 描述清晰

### 练习场景（Practice）
- [ ] 题目聚焦单一知识点
- [ ] 题目数量较多（15-30题）
- [ ] 难度从易到难递进
- [ ] 题目有变化但核心相同
- [ ] 每题有 practice_info
- [ ] 提供 hints 引导

### 考试场景（Exam）
- [ ] 题目覆盖面广
- [ ] 难度分布合理（易3中5难2）
- [ ] 题型多样化
- [ ] 有区分度设计
- [ ] 每题有 exam_info
- [ ] 评分标准详细
- [ ] 预估时间合理
