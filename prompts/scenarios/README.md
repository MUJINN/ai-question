# 按场景分的提示词使用指南

## 📁 文件结构

```
prompts/scenarios/
├── quiz-system.md        # 测验场景 - System Prompt
├── quiz-user.md          # 测验场景 - User Prompt 模板
├── practice-system.md    # 练习场景 - System Prompt
├── practice-user.md      # 练习场景 - User Prompt 模板
├── exam-system.md        # 考试场景 - System Prompt
├── exam-user.md          # 考试场景 - User Prompt 模板
└── README.md             # 本文件
```

---

## 🎯 三种场景对比

| 场景 | 目标 | 题目特点 | 推荐题型 | System Prompt |
|------|------|----------|----------|---------------|
| **quiz** | 发现问题 | 诊断性、梯度设计、干扰项映射 | 选择题、判断题 | [quiz-system.md](quiz-system.md) |
| **practice** | 强化巩固 | 聚焦性、变式重复、难度递进 | 填空题、计算题 | [practice-system.md](practice-system.md) |
| **exam** | 综合考察 | 全面性、区分度、详细评分标准 | 全题型组合 | [exam-system.md](exam-system.md) |

---

## 🔧 在 N8N 中使用

### 方法一：Switch 节点（推荐）

```
Webhook 接收请求
    ↓
提取参数（获取 scenario）
    ↓
Switch 节点（根据 scenario 分流）
    ├─ quiz → 读取 quiz-system.md + quiz-user.md
    ├─ practice → 读取 practice-system.md + practice-user.md
    └─ exam → 读取 exam-system.md + exam-user.md
    ↓
调用 LLM 生成题目
```

### Switch 节点配置

```javascript
// Switch 节点的路由规则
{
  "rules": [
    {
      "value": "quiz",
      "output": 0
    },
    {
      "value": "practice",
      "output": 1
    },
    {
      "value": "exam",
      "output": 2
    }
  ]
}
```

### 方法二：动态读取文件

```javascript
// Code 节点：根据 scenario 选择对应的 System Prompt
const scenario = $input.item.json.scenario || 'quiz';

const systemPrompts = {
  quiz: '你是一位资深命题专家，擅长设计用于快速诊断学生薄弱点的测验题目...',
  practice: '你是一位资深命题专家，擅长设计用于强化巩固特定技能的练习题目...',
  exam: '你是一位资深命题专家，擅长设计用于综合考察学习效果的考试题目...'
};

return {
  json: {
    ...$input.item.json,
    system_prompt: systemPrompts[scenario] || systemPrompts.quiz
  }
};
```

---

## 📝 User Prompt 变量映射

所有场景的 User Prompt 都支持以下变量：

| 变量 | 说明 | 示例 |
|------|------|------|
| `{subject_name}` | 学科名称 | "数学" |
| `{grade}` | 年级 | "高一" |
| `{knowledge_point}` | 知识点 | "二次函数" |
| `{question_config}` | 题目配置详情 | "选择题×2，填空题×1" |
| `{question_count}` | 总题量 | 3 |
| `{reference_question_content}` | 参考题目 | "内容：xxx\n答案：xxx" |
| `{error_analysis_content}` | 错误分析 | "- 公式错误\n- 计算错误" |

### 特定场景的额外变量

**practice 场景**：
- `{target_skill}`: 目标技能

**exam 场景**：
- `{total_score}`: 总分
- `{time_limit}`: 时间限制

---

## 🔄 完整的 N8N 工作流配置

### 1. Webhook 节点
接收 POST 请求，参数包括：
- `scenario`: "quiz" / "practice" / "exam"
- `subject_name`: 学科
- `grade`: 年级
- `knowledge_point`: 知识点
- `question_config`: 题目配置数组
- 其他参数...

### 2. Code 节点：处理参数
```javascript
const scenario = $input.item.json.scenario || 'quiz';
const questionConfig = $input.item.json.question_config || [];

// 生成题目配置详情
const configDetails = questionConfig.map(q =>
  `${q.type}×${q.count}${q.difficulty ? `(${q.difficulty})` : ''}`
).join('、');

// 处理参考题目
const refQuestion = $input.item.json.reference_question;
const refContent = refQuestion
  ? `内容：${refQuestion.content}\n答案：${refQuestion.answer}`
  : '无';

// 处理错误分析
const errors = $input.item.json.error_analysis || [];
const errorContent = errors.length > 0
  ? errors.map(e => `- ${e.error}`).join('\n')
  : '无';

return {
  json: {
    scenario: scenario,
    subject_name: $input.item.json.subject_name,
    grade: $input.item.json.grade,
    knowledge_point: $input.item.json.knowledge_point,
    question_config: configDetails,
    question_count: questionConfig.reduce((sum, q) => sum + q.count, 0),
    reference_question_content: refContent,
    error_analysis_content: errorContent,
    total_score: $input.item.json.total_score || 100,
    time_limit: $input.item.json.time_limit || 60,
    target_skill: $input.item.json.target_skill || '相关技能'
  }
};
```

### 3. Switch 节点
根据 `scenario` 分流到不同的提示词路径

### 4. HTTP Request 节点（调用 LLM）
```json
{
  "model": "doubao-seed-2.0-pro",
  "messages": [
    {
      "role": "system",
      "content": "{{ $json.system_prompt }}"
    },
    {
      "role": "user",
      "content": "{{ $json.user_prompt }}"
    }
  ],
  "temperature": 0.7
}
```

---

## 📊 各场景的输入示例

### Quiz 场景
```json
{
  "scenario": "quiz",
  "subject_name": "数学",
  "grade": "高一",
  "knowledge_point": "二次函数",
  "question_config": [
    {"type": "选择题", "count": 3},
    {"type": "判断题", "count": 2}
  ]
}
```

### Practice 场景
```json
{
  "scenario": "practice",
  "subject_name": "数学",
  "grade": "高一",
  "knowledge_point": "顶点坐标求解",
  "question_config": [
    {"type": "填空题", "count": 5}
  ],
  "target_skill": "顶点坐标公式应用"
}
```

### Exam 场景
```json
{
  "scenario": "exam",
  "subject_name": "数学",
  "grade": "高一",
  "knowledge_point": "二次函数全章",
  "question_config": [
    {"type": "选择题", "count": 3, "difficulty": "easy"},
    {"type": "选择题", "count": 2, "difficulty": "medium"},
    {"type": "填空题", "count": 1, "difficulty": "medium"},
    {"type": "解答题", "count": 1, "difficulty": "hard"}
  ],
  "total_score": 100,
  "time_limit": 90
}
```

---

## 🚀 快速测试

```bash
# 测试 Quiz 场景
curl -X POST https://n8n.iyunxiao.com/webhook/ai_group/ai-question \
  -H "Content-Type: application/json" \
  -d '{
    "scenario": "quiz",
    "subject_name": "数学",
    "grade": "高一",
    "knowledge_point": "二次函数",
    "question_config": [
      {"type": "选择题", "count": 2}
    ]
  }'

# 测试 Practice 场景
curl -X POST https://n8n.iyunxiao.com/webhook/ai_group/ai-question \
  -H "Content-Type: application/json" \
  -d '{
    "scenario": "practice",
    "subject_name": "数学",
    "grade": "高一",
    "knowledge_point": "顶点坐标",
    "question_config": [
      {"type": "填空题", "count": 3}
    ]
  }'

# 测试 Exam 场景
curl -X POST https://n8n.iyunxiao.com/webhook/ai_group/ai-question \
  -H "Content-Type: application/json" \
  -d '{
    "scenario": "exam",
    "subject_name": "数学",
    "grade": "高一",
    "knowledge_point": "二次函数",
    "question_config": [
      {"type": "选择题", "count": 2},
      {"type": "填空题", "count": 1}
    ]
  }'
```

---

## 💡 设计思路

### 为什么按场景分？

1. **实际需求**：一次请求可能包含多种题型
   ```json
   {
     "scenario": "exam",
     "question_config": [
       {"type": "选择题", "count": 3},
       {"type": "填空题", "count": 2},
       {"type": "解答题", "count": 1}
     ]
   }
   ```

2. **场景影响整体风格**：场景决定命题思路，影响所有题型

3. **维护简单**：3个场景 vs 6个题型

4. ** Few-Shot 示例更统一**：每个场景内的示例风格一致

### 场景如何处理多题型？

每个场景的提示词都包含所有题型的说明和示例：
- 题型格式说明（选择题、填空题、解答题等）
- 多种题型的 Few-Shot 示例
- 明确说明不同题型的特殊要求

---

**更新日期**: 2025-03-05
