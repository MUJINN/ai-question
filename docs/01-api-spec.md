# 智能命题系统 - API 接口规范

## 1. Webhook 请求接口

### 接口地址
```
POST /ai_group/ai-question
```

### 请求头
```json
{
  "Content-Type": "application/json"
}
```

### 请求体参数

| 参数名 | 类型 | 必填 | 说明 | 示例 |
|--------|------|------|------|------|
| subject | string | 是 | 学科 | "数学"、"物理"、"化学" |
| grade | string | 是 | 年级 | "高一"、"初二"、"小学五年级" |
| difficulty | string | 否 | 难度等级 | "easy"、"medium"、"hard"（默认：medium） |
| knowledge_point | string | 是 | 目标知识点 | "二次函数的图像与性质" |
| scenario | string | 否 | 应用场景 | "quiz"（测验）、"practice"（练习）、"exam"（考试） |
| scenario_config | object | 否 | 场景特定配置 | 见下方 |
| reference_question | object | 否 | 参考题目（用于学习风格） | 见下方 |
| question_count | number | 否 | 生成题目数量（简单模式） | 默认：1，最大：5 |
| question_types | array | 否 | 题型列表（简单模式） | ["选择题", "填空题"] |
| question_config | array | 否 | 题目详细配置（高级模式） | 见下方 |
| error_analysis | array | 否 | 学生常见错误分析 | 见下方 |

**说明**：
- `question_count` + `question_types`：简单模式，指定总数量和题型列表（平均分配）
- `question_config`：高级模式，精确控制每种题型的数量和难度
- 两者同时存在时，`question_config` 优先级更高

### question_config 结构（高级模式）
```json
[
  {
    "type": "选择题",
    "count": 2,
    "difficulty": "easy"
  },
  {
    "type": "填空题",
    "count": 1,
    "difficulty": "medium"
  },
  {
    "type": "解答题",
    "count": 1,
    "difficulty": "hard"
  }
]
```

**支持的题型**：
- 选择题
- 填空题
- 解答题
- 证明题
- 计算题
- 判断题

### reference_question 结构
```json
{
  "content": "题目内容",
  "answer": "参考答案",
  "knowledge_points": ["知识点1", "知识点2"],
  "error_reasons": ["学生常见错误1", "学生常见错误2"]
}
```

### error_analysis 结构
```json
[
  {
    "error_type": "概念理解错误",
    "description": "学生对二次函数开口方向与系数关系的理解不清晰"
  },
  {
    "error_type": "计算错误",
    "description": "在求解顶点坐标时计算错误"
  }
]
```

### scenario_config 结构（场景配置）

#### quiz（测验场景）
```json
{
  "purpose": "diagnostic",
  "difficulty_distribution": {
    "easy": 0.3,
    "medium": 0.5,
    "hard": 0.2
  },
  "focus_points": ["知识点1", "知识点2"],
  "diagnostic_granularity": "fine"
}
```

#### practice（练习场景）
```json
{
  "practice_mode": "intensive",
  "target_skill": "具体技能名称",
  "intensity": "high",
  "progression": "easy_to_hard",
  "variations": ["变式1", "变式2"],
  "retry_count": 3
}
```

#### exam（考试场景）
```json
{
  "exam_type": "unit_test",
  "total_score": 150,
  "time_limit": 120,
  "difficulty_distribution": {
    "easy": 0.3,
    "medium": 0.5,
    "hard": 0.2
  },
  "knowledge_coverage": ["知识点1", "知识点2"],
  "cognitive_levels": {
    "memory": 0.2,
    "understanding": 0.3,
    "application": 0.3,
    "synthesis": 0.2
  }
}
```

---

## 2. 响应接口规范

### 成功响应

#### 选择题响应示例
```json
{
  "success": true,
  "data": {
    "questions": [
      {
        "id": "q_20250304_001",
        "content": "若二次函数 y = -x² + 6x - 8 的图像经过点 A(1, m)，则 m 的值为（  ）",
        "type": "选择题",
        "difficulty": "medium",
        "knowledge_points": ["二次函数", "求函数值", "图像上点的坐标"],
        "options": {
          "A": "-3",
          "B": "-1",
          "C": "1",
          "D": "3"
        },
        "answer": "A",
        "analysis": "将点 A(1, m) 的坐标代入函数解析式：当 x=1 时，y = -1² + 6×1 - 8 = -3",
        "explanation": "本题考查二次函数图像上点的坐标特征",
        "trap_design": {
          "trap_points": ["选项B是只计算了 -1+6 的结果"],
          "error_mapping": ["计算错误：中间步骤出错"]
        }
      }
    ],
    "validation": {
      "passed": true,
      "score": 95,
      "issues": [],
      "suggestions": []
    }
  },
  "metadata": {
    "generated_at": "2025-03-04T10:30:00Z",
    "model": "doubao-seed-2.0-pro",
    "validator_model": "glm-4.7",
    "generation_time_ms": 3500
  }
}
```

#### 填空题响应示例
```json
{
  "success": true,
  "data": {
    "questions": [
      {
        "id": "q_20250304_002",
        "content": "已知函数 f(x) = x² - 4x + 3，则 f(x) 的对称轴为 ______，顶点坐标为 ______。",
        "type": "填空题",
        "difficulty": "easy",
        "knowledge_points": ["二次函数", "对称轴", "顶点坐标"],
        "blank_count": 2,
        "blank_hints": ["对称轴公式：x = -b/(2a)", "顶点坐标为（对称轴坐标，函数值）"],
        "answer": "x=2；(2, -1)",
        "analysis": "对于二次函数 f(x) = ax² + bx + c，对称轴为 x = -b/(2a) = 2",
        "explanation": "本题考查二次函数的基本性质",
        "trap_design": {
          "trap_points": ["学生可能忘记对称轴公式中的负号"],
          "error_mapping": ["公式记忆错误"]
        }
      }
    ],
    "validation": {
      "passed": true,
      "score": 92,
      "issues": [],
      "suggestions": []
    }
  }
}
```

#### 解答题响应示例
```json
{
  "success": true,
  "data": {
    "questions": [
      {
        "id": "q_20250304_003",
        "content": "已知二次函数 f(x) = x² - 4x + 3\n（1）求函数的对称轴和顶点坐标；\n（2）求函数与 x 轴的交点坐标。",
        "type": "解答题",
        "difficulty": "medium",
        "knowledge_points": ["二次函数", "对称轴", "顶点坐标", "图像与坐标轴交点"],
        "answer": "（1）对称轴：x=2，顶点坐标：(2, -1)\n（2）交点为(1,0)和(3,0)",
        "steps": [
          "对称轴为 x = -b/(2a) = -(-4)/(2×1) = 2",
          "顶点横坐标为 2，纵坐标为 f(2) = 2² - 4×2 + 3 = -1",
          "令 f(x) = 0，得 x² - 4x + 3 = 0",
          "解方程：(x-1)(x-3) = 0，得 x₁ = 1，x₂ = 3"
        ],
        "scoring_criteria": {
          "method": {"score": 3, "description": "使用正确的公式和方法"},
          "calculation": {"score": 4, "description": "计算过程正确，结果准确"},
          "answer": {"score": 2, "description": "最终答案正确"},
          "total": 9
        },
        "analysis": "本题综合考查二次函数的性质",
        "explanation": "本题是二次函数的综合应用题",
        "trap_design": {
          "trap_points": ["对称轴公式可能记错为 x = b/(2a)"],
          "error_mapping": ["公式记忆错误", "计算符号错误"]
        }
      }
    ],
    "validation": {
      "passed": true,
      "score": 88,
      "issues": [],
      "suggestions": []
    }
  }
}
```

### 错误响应
```json
{
  "success": false,
  "error": {
    "code": "INVALID_INPUT",
    "message": "请求参数不完整",
    "details": {
      "missing_fields": ["knowledge_point"]
    }
  }
}
```

---

## 3. 质量评分标准

| 分数区间 | 等级 | 说明 | 处理策略 |
|----------|------|------|----------|
| 90-100 | 优秀 | 直接使用 | 直接输出 |
| 70-89 | 良好 | 可用有小问题 | 标记建议修改 |
| 60-69 | 及格 | 需要修改 | 返回修改建议 |
| 0-59 | 不及格 | 不可用 | 触发重新生成 |

---

## 4. 错误码定义

| 错误码 | 说明 |
|--------|------|
| INVALID_INPUT | 请求参数不完整或格式错误 |
| MODEL_ERROR | 生成模型调用失败 |
| VALIDATION_FAILED | 校验失败且达到最大重试次数 |
| RATE_LIMIT_EXCEEDED | 超出调用频率限制 |
| INTERNAL_ERROR | 内部服务错误 |
