# 多题型测试用例

## 测试用例 1：简单模式 - 指定题型列表

### 请求
```json
{
  "subject": "数学",
  "grade": "高一",
  "knowledge_point": "二次函数的图像与性质",
  "question_count": 3,
  "question_types": ["选择题", "填空题"]
}
```

### 预期行为
- 生成 2 道选择题 + 1 道填空题（平均分配）
- 或 1 道选择题 + 2 道填空题（取决于分配算法）

---

## 测试用例 2：高级模式 - 精确配置

### 请求
```json
{
  "subject": "数学",
  "grade": "高一",
  "knowledge_point": "二次函数的图像与性质",
  "question_config": [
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
      "difficulty": "medium"
    }
  ]
}
```

### 预期响应
```json
{
  "success": true,
  "data": {
    "questions": [
      {
        "id": "q_001",
        "type": "选择题",
        "content": "若二次函数 y = -x² + 6x - 8 的图像经过点 A(1, m)，则 m 的值为（  ）",
        "difficulty": "easy",
        "options": {
          "A": "-3",
          "B": "-1",
          "C": "1",
          "D": "3"
        },
        "answer": "A",
        "analysis": "...",
        "explanation": "...",
        "trap_design": {...}
      },
      {
        "id": "q_002",
        "type": "选择题",
        "content": "...",
        "options": {...},
        ...
      },
      {
        "id": "q_003",
        "type": "填空题",
        "content": "已知函数 f(x) = x² - 4x + 3，则 f(x) 的对称轴为 ______，顶点坐标为 ______。",
        "blank_count": 2,
        "answer": "x=2；(2, -1)",
        ...
      },
      {
        "id": "q_004",
        "type": "解答题",
        "content": "已知二次函数 f(x) = x² - 4x + 3\\n（1）求函数的对称轴和顶点坐标；\\n（2）求函数与 x 轴的交点坐标。",
        "steps": [...],
        "scoring_criteria": {...},
        ...
      }
    ],
    "validation": {
      "passed": true,
      "score": 87,
      ...
    }
  }
}
```

---

## 测试用例 3：纯选择题（默认模式）

### 请求
```json
{
  "subject": "数学",
  "grade": "高一",
  "knowledge_point": "二次函数的图像与性质",
  "question_count": 2
}
```

### 预期行为
- 未指定 `question_types`，默认生成选择题

---

## 测试用例 4：物理 - 多种题型组合

### 请求
```json
{
  "subject": "物理",
  "grade": "高二",
  "knowledge_point": "牛顿第二定律的应用",
  "question_config": [
    {
      "type": "选择题",
      "count": 1,
      "difficulty": "easy"
    },
    {
      "type": "计算题",
      "count": 1,
      "difficulty": "medium"
    }
  ],
  "reference_question": {
    "content": "质量为2kg的物体放在光滑水平面上，受到大小为10N的水平拉力作用，求物体的加速度。",
    "answer": "根据牛顿第二定律 F=ma，得 a = F/m = 10/2 = 5 m/s²",
    "knowledge_points": ["牛顿第二定律", "加速度"]
  },
  "error_analysis": [
    {
      "error_type": "公式应用错误",
      "description": "学生混淆F=ma和m=F/a，直接用质量除以力"
    }
  ]
}
```

### 预期响应
```json
{
  "success": true,
  "data": {
    "questions": [
      {
        "type": "选择题",
        "content": "一个质量为5kg的物体，在光滑水平面上受到15N的水平拉力作用，物体的加速度为（  ）",
        "options": {
          "A": "2 m/s²",
          "B": "3 m/s²",
          "C": "5 m/s²",
          "D": "75 m/s²"
        },
        "answer": "B",
        ...
      },
      {
        "type": "计算题",
        "content": "质量为4kg的物体放在光滑水平面上，受到大小为20N的水平拉力作用。求：\n（1）物体的加速度；\n（2）若物体初速度为2m/s，求3秒后的速度。",
        "steps": [
          "（1）根据牛顿第二定律 F=ma",
          "a = F/m = 20/4 = 5 m/s²",
          "（2）根据速度公式 v = v₀ + at",
          "v = 2 + 5×3 = 17 m/s"
        ],
        "scoring_criteria": {
          "formula": {"score": 2, "description": "正确使用F=ma公式"},
          "calculation1": {"score": 2, "description": "加速度计算正确"},
          "formula2": {"score": 2, "description": "正确使用速度公式"},
          "calculation2": {"score": 2, "description": "速度计算正确"},
          "total": 8
        },
        "answer": "（1）5 m/s²；（2）17 m/s",
        ...
      }
    ]
  }
}
```

---

## 测试用例 5：数学证明题

### 请求
```json
{
  "subject": "数学",
  "grade": "高一",
  "knowledge_point": "二次函数与不等式",
  "question_config": [
    {
      "type": "证明题",
      "count": 1,
      "difficulty": "medium"
    }
  ]
}
```

### 预期响应
```json
{
  "success": true,
  "data": {
    "questions": [
      {
        "type": "证明题",
        "content": "已知函数 f(x) = x² - 2x + 1，证明：对于任意实数 x，都有 f(x) ≥ 0。",
        "answer": "证明：f(x) = x² - 2x + 1 = (x-1)²，由于任意实数的平方都非负，所以 (x-1)² ≥ 0，即 f(x) ≥ 0。得证。",
        "proof_outline": "使用配方法将二次函数变形为完全平方式，然后利用平方的非负性证明不等式成立。",
        "key_steps": [
          "识别二次函数解析式",
          "应用配方法：f(x) = x² - 2x + 1 = (x-1)²",
          "利用实数平方的非负性"
        ],
        "steps": [
          "对于函数 f(x) = x² - 2x + 1",
          "使用配方法：f(x) = (x² - 2x + 1) = (x-1)²",
          "因为对于任意实数 x，都有 (x-1)² ≥ 0（实数的平方非负）",
          "所以 f(x) = (x-1)² ≥ 0 恒成立",
          "证毕"
        ],
        ...
      }
    ]
  }
}
```

---

## 测试用例 6：化学 - 判断题

### 请求
```json
{
  "subject": "化学",
  "grade": "高一",
  "knowledge_point": "氧化还原反应",
  "question_config": [
    {
      "type": "判断题",
      "count": 2,
      "difficulty": "easy"
    }
  ]
}
```

### 预期响应
```json
{
  "success": true,
  "data": {
    "questions": [
      {
        "type": "判断题",
        "content": "有单质生成的反应一定是氧化还原反应。",
        "answer": "正确",
        "analysis": "因为单质中元素的化合价为0，从化合物变为单质，化合价必然发生变化，所以是氧化还原反应。",
        ...
      },
      {
        "type": "判断题",
        "content": "化合反应一定是氧化还原反应。",
        "answer": "错误",
        "analysis": "例如：CaO + H₂O = Ca(OH)₂，该反应中没有元素化合价变化，不是氧化还原反应。",
        ...
      }
    ]
  }
}
```

---

## 测试用例 7：边界情况 - 不支持的题型

### 请求
```json
{
  "subject": "数学",
  "grade": "高一",
  "knowledge_point": "二次函数",
  "question_config": [
    {
      "type": "作文题",
      "count": 1
    }
  ]
}
```

### 预期行为
- 系统应该返回错误或尝试生成（取决于实现）
- 建议：在前端限制可选题型

---

## 测试用例 8：大规模生成

### 请求
```json
{
  "subject": "数学",
  "grade": "高三",
  "knowledge_point": "导数的应用",
  "question_config": [
    {"type": "选择题", "count": 3, "difficulty": "easy"},
    {"type": "选择题", "count": 3, "difficulty": "medium"},
    {"type": "填空题", "count": 2, "difficulty": "medium"},
    {"type": "解答题", "count": 2, "difficulty": "hard"}
  ]
}
```

### 预期行为
- 总共生成 10 道题目
- 测试系统的批量处理能力
- 验证不同难度的题目分布

---

## cURL 测试命令

### 测试 1：简单模式
```bash
curl -X POST https://n8n.iyunxiao.com/webhook/ai_group/ai-question \
  -H "Content-Type: application/json" \
  -d '{
    "subject": "数学",
    "grade": "高一",
    "knowledge_point": "二次函数的图像与性质",
    "question_count": 3,
    "question_types": ["选择题", "填空题"]
  }'
```

### 测试 2：高级模式
```bash
curl -X POST https://n8n.iyunxiao.com/webhook/ai_group/ai-question \
  -H "Content-Type: application/json" \
  -d '{
    "subject": "数学",
    "grade": "高一",
    "knowledge_point": "二次函数的图像与性质",
    "question_config": [
      {"type": "选择题", "count": 1, "difficulty": "medium"},
      {"type": "填空题", "count": 1, "difficulty": "easy"},
      {"type": "解答题", "count": 1, "difficulty": "medium"}
    ]
  }'
```

### 测试 3：带参考题目和错误分析
```bash
curl -X POST https://n8n.iyunxiao.com/webhook/ai_group/ai-question \
  -H "Content-Type: application/json" \
  -d '{
    "subject": "数学",
    "grade": "高一",
    "knowledge_point": "二次函数的图像与性质",
    "question_config": [
      {"type": "选择题", "count": 2}
    ],
    "reference_question": {
      "content": "已知函数 f(x) = x² - 4x + 3，求函数的对称轴和顶点坐标。",
      "answer": "对称轴 x=2，顶点坐标(2, -1)",
      "knowledge_points": ["二次函数", "对称轴", "顶点坐标"]
    },
    "error_analysis": [
      {
        "error_type": "公式记忆错误",
        "description": "对称轴公式记错"
      },
      {
        "error_type": "计算错误",
        "description": "顶点坐标计算时符号错误"
      }
    ]
  }'
```

### 测试 4：物理计算题
```bash
curl -X POST https://n8n.iyunxiao.com/webhook/ai_group/ai-question \
  -H "Content-Type: application/json" \
  -d '{
    "subject": "物理",
    "grade": "高二",
    "knowledge_point": "牛顿第二定律的应用",
    "question_config": [
      {"type": "选择题", "count": 1, "difficulty": "easy"},
      {"type": "计算题", "count": 1, "difficulty": "medium"}
    ]
  }'
```

---

## 验证检查清单

### 选择题验证
- [ ] 包含 `options` 字段（A、B、C、D）
- [ ] `answer` 是 A/B/C/D 之一
- [ ] 干扰项基于常见错误设计
- [ ] 不包含 `blank_count`、`steps` 等其他题型字段

### 填空题验证
- [ ] 包含 `blank_count` 字段
- [ ] `answer` 使用分号分隔多个答案
- [ ] 可选包含 `blank_hints`
- [ ] 不包含 `options` 字段

### 解答题验证
- [ ] 包含 `steps` 数组
- [ ] 包含 `scoring_criteria` 对象
- [ ] `total` 等于各项 `score` 之和
- [ ] 不包含 `options` 字段

### 计算题验证
- [ ] 包含 `steps` 数组
- [ ] 包含 `scoring_criteria` 对象
- [ ] 计算步骤完整

### 证明题验证
- [ ] 包含 `proof_outline`
- [ ] 包含 `key_steps` 数组
- [ ] `steps` 以"证明："开头
- [ ] 以"得证"或"证毕"结尾

### 判断题验证
- [ ] `answer` 是"正确"或"错误"
- [ ] 不包含 `options` 字段
- [ ] 题目陈述明确，无模糊词汇

---

## 常见问题排查

### 问题1：所有题目都包含 `options` 字段
**原因**：提示词未正确传达"根据题型只添加对应字段"的要求
**解决**：检查提示词中的示例是否清晰

### 问题2：填空题的 `blank_count` 与实际不符
**原因**：模型没有正确数空的数量
**解决**：在解析时验证 `blank_count`，或在提示词中强调

### 问题3：解答题缺少 `scoring_criteria`
**原因**：模型遗漏了该字段
**解决**：在校验阶段检查该字段，不通过时重新生成

### 问题4：题型字段混用
**原因**：模型混淆了不同题型的字段要求
**解决**：在提示词中用更清晰的格式分隔不同题型的字段
