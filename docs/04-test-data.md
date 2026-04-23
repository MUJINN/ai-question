# 测试数据和用例

## 测试用例 1：基础数学选择题生成

### 请求示例
```json
{
  "subject": "数学",
  "grade": "高一",
  "difficulty": "medium",
  "knowledge_point": "二次函数的图像与性质",
  "question_count": 2,
  "reference_question": {
    "content": "已知函数 f(x) = x² - 4x + 3，求函数的对称轴和顶点坐标。",
    "answer": "对称轴 x=2，顶点坐标(2, -1)",
    "knowledge_points": ["二次函数", "对称轴", "顶点坐标"]
  },
  "error_analysis": [
    {
      "error_type": "概念理解错误",
      "description": "学生对二次函数开口方向与系数关系的理解不清晰"
    },
    {
      "error_type": "计算错误",
      "description": "在求解顶点坐标时计算错误"
    }
  ]
}
```

### 预期响应（成功）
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
        "analysis": "将点 A(1, m) 的坐标代入函数解析式：当 x=1 时，y = -1² + 6×1 - 8 = -1 + 6 - 8 = -3，所以 m = -3。故选 A。",
        "explanation": "本题考查二次函数图像上点的坐标特征，学生需要理解函数图像上点的坐标满足函数解析式这一基本概念。",
        "trap_design": {
          "trap_points": [
            "选项B是只计算了 -1+6 的结果",
            "选项C是计算 -1+6-8 时符号错误",
            "选项D是完全忽略了负号"
          ],
          "error_mapping": [
            "计算错误：中间步骤出错",
            "概念错误：忽略负号影响"
          ]
        }
      }
    ],
    "validation": {
      "passed": true,
      "score": 92,
      "issues": [],
      "suggestions": []
    }
  },
  "metadata": {
    "generated_at": "2025-03-04T10:30:00Z",
    "model": "doubao-seed-2.0-pro",
    "validator_model": "glm-4.7",
    "generation_time_ms": 3500,
    "retry_count": 0
  }
}
```

---

## 测试用例 2：物理力学题目生成

### 请求示例
```json
{
  "subject": "物理",
  "grade": "高二",
  "difficulty": "hard",
  "knowledge_point": "牛顿第二定律的应用",
  "question_count": 1,
  "reference_question": {
    "content": "质量为2kg的物体放在光滑水平面上，受到大小为10N的水平拉力作用，求物体的加速度。",
    "answer": "根据牛顿第二定律 F=ma，得 a = F/m = 10/2 = 5 m/s²",
    "knowledge_points": ["牛顿第二定律", "加速度"]
  },
  "error_analysis": [
    {
      "error_type": "公式应用错误",
      "description": "学生混淆F=ma和m=F/a，直接用质量除以力"
    },
    {
      "error_type": "单位换算错误",
      "description": "忽略力的单位是N，加速度单位是m/s²"
    }
  ]
}
```

---

## 测试用例 3：化学选择题生成

### 请求示例
```json
{
  "subject": "化学",
  "grade": "高一",
  "difficulty": "easy",
  "knowledge_point": "氧化还原反应的判断",
  "question_count": 3,
  "reference_question": {
    "content": "下列反应中，属于氧化还原反应的是（  ）\nA. CaO + H₂O = Ca(OH)₂\nB. CaCO₃ = CaO + CO₂↑\nC. 2H₂ + O₂ = 2H₂O\nD. HCl + NaOH = NaCl + H₂O",
    "answer": "C",
    "knowledge_points": ["氧化还原反应", "化合价变化"]
  },
  "error_analysis": [
    {
      "error_type": "概念混淆",
      "description": "学生认为所有化学反应都是氧化还原反应"
    },
    {
      "error_type": "判断方法错误",
      "description": "只看是否有氧气参与，而不是看化合价是否变化"
    }
  ]
}
```

---

## 测试用例 4：参数不完整（错误场景）

### 请求示例
```json
{
  "subject": "数学",
  "grade": "高一"
}
```

### 预期响应（失败）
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

## 测试用例 5：无参考题目（最小化输入）

### 请求示例
```json
{
  "subject": "数学",
  "grade": "初二",
  "difficulty": "easy",
  "knowledge_point": "一元一次方程的解法",
  "question_count": 1
}
```

---

## 测试用例 6：多题目生成（压力测试）

### 请求示例
```json
{
  "subject": "数学",
  "grade": "高三",
  "difficulty": "hard",
  "knowledge_point": "导数的应用",
  "question_count": 5,
  "reference_question": {
    "content": "求函数 f(x) = x³ - 3x² + 2 的单调区间。",
    "answer": "f'(x) = 3x² - 6x = 3x(x-2)，当x<0或x>2时f'(x)>0递增，当0<x<2时f'(x)<0递减",
    "knowledge_points": ["导数", "单调性"]
  },
  "error_analysis": [
    {
      "error_type": "求导错误",
      "description": "复合函数求导时链式法则应用错误"
    }
  ]
}
```

---

## 使用 cURL 测试

### 基础测试
```bash
curl -X POST https://n8n.iyunxiao.com/webhook/ai_group/ai-question \
  -H "Content-Type: application/json" \
  -d '{
    "subject": "数学",
    "grade": "高一",
    "difficulty": "medium",
    "knowledge_point": "二次函数的图像与性质",
    "question_count": 2,
    "reference_question": {
      "content": "已知函数 f(x) = x² - 4x + 3，求函数的对称轴和顶点坐标。",
      "answer": "对称轴 x=2，顶点坐标(2, -1)",
      "knowledge_points": ["二次函数", "对称轴", "顶点坐标"]
    },
    "error_analysis": [
      {
        "error_type": "概念理解错误",
        "description": "学生对二次函数开口方向与系数关系的理解不清晰"
      }
    ]
  }'
```

### 快速测试（无参考题）
```bash
curl -X POST https://n8n.iyunxiao.com/webhook/ai_group/ai-question \
  -H "Content-Type: application/json" \
  -d '{
    "subject": "数学",
    "grade": "高一",
    "difficulty": "medium",
    "knowledge_point": "二次函数的图像与性质",
    "question_count": 1
  }'
```

---

## 测试检查清单

### 功能测试
- [ ] 正常请求能成功返回题目
- [ ] 返回的JSON格式正确
- [ ] 题目内容包含所有必需字段
- [ ] 答案解析详细准确
- [ ] 校验评分在合理范围内
- [ ] 元数据包含正确的时间戳和模型信息

### 异常测试
- [ ] 缺少必填参数时返回错误
- [ ] 参数格式错误时返回错误
- [ ] 生成失败时能正确处理
- [ ] 校验不通过时能重试
- [ ] 超过重试次数时返回失败

### 性能测试
- [ ] 单题生成时间 < 5秒
- [ ] 多题生成时间线性增长
- [ ] 重试机制正常工作
- [ ] 并发请求时系统稳定

### 质量测试
- [ ] 生成的题目知识点准确
- [ ] 题目难度符合要求
- [ ] 选项设计合理（选择题）
- [ ] 答案解析完整
- [ ] 针对学生错误设计陷阱

---

## 常见问题排查

### 问题1：返回 "参数不完整"
**检查**：确认请求体包含 subject、grade、knowledge_point 三个必填字段

### 问题2：生成结果为空
**检查**：
- 查看生成模型的日志输出
- 检查提示词是否正确构建
- 确认API密钥有效

### 问题3：校验总是失败
**检查**：
- 查看校验结果的 issues 字段
- 根据具体问题调整生成提示词
- 考虑降低难度要求

### 问题4：JSON解析错误
**检查**：
- 查看模型的原始输出
- 检查是否包含 ```json 标记
- 调整解析逻辑处理不同格式
