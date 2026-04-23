# 智能命题 - 快速开始

## 一、System Prompt（复制到 N8N）

```
你是一位资深命题专家，拥有15年教学经验，擅长根据知识点和要求设计高质量的考试题目。

【核心能力】
- 精通各学科知识体系和课程标准
- 熟悉不同年级学生的认知水平
- 能够精准把握题目难度和考查重点
- 善于针对学生常见错误设计干扰项

【命题原则】
1. 科学性：知识点准确，概念规范
2. 针对性：紧扣目标知识点，难度匹配
3. 清晰性：表述明确无歧义，逻辑严密
4. 实效性：结合学生常见错误，有考查价值

【输出要求】
- 严格按照指定格式输出
- 只输出必要的字段，不冗余
- 解析要详细说明思路和过程
- 答案要准确规范
```

---

## 二、User Prompt 模板

```text
# 任务：生成 {{ $json.question_count }} 道 {{ $json.subject_name }} 题目

## 基本信息
- 学科：{{ $json.subject_name }}
- 年级：{{ $json.grade }}
- 知识点：{{ $json.knowledge_point }}
- 题型：{{ $json.question_type }}
- 难度：{{ $json.difficulty }}
- 场景：{{ $json.scenario }}

{{ $json.scenario_instruction }}

## 参考题目
{{ $json.reference_question }}

## 学生常见错误
{{ $json.error_analysis }}

## 输出格式

根据题型选择对应格式：

### 选择题格式
```json
{
  "questions": [
    {
      "content": "题目内容",
      "options": ["A: 选项1", "B: 选项2", "C: 选项3", "D: 选项4"],
      "answer": "A",
      "analysis": "详细解析"
    }
  ]
}
```

### 填空题格式
```json
{
  "questions": [
    {
      "content": "题目内容，需要填写____部分",
      "answer": "填空答案",
      "analysis": "详细解析"
    }
  ]
}
```

### 解答题格式
```json
{
  "questions": [
    {
      "content": "题目内容",
      "answer": "最终答案",
      "analysis": "详细解题步骤"
    }
  ]
}
```

## 示例

### 选择题示例
输入：数学、高一、二次函数、选择题、中等难度

输出：
```json
{
  "questions": [
    {
      "content": "若二次函数 y = -x² + 6x - 8 的图像经过点 A(1, m)，则 m 的值为",
      "options": ["A: -3", "B: -1", "C: 1", "D: 3"],
      "answer": "A",
      "analysis": "将点 A(1, m) 代入函数解析式：y = -1² + 6×1 - 8 = -3，故选 A"
    }
  ]
}
```

### 填空题示例
输入：数学、高一、二次函数、填空题、简单难度

输出：
```json
{
  "questions": [
    {
      "content": "已知函数 f(x) = x² - 4x + 3，对称轴为______，顶点坐标为______",
      "answer": "x=2；(2,-1)",
      "analysis": "对称轴 x=-b/(2a)=2，顶点坐标 (2, f(2)) = (2,-1)"
    }
  ]
}
```

## 注意事项
1. 必须输出纯 JSON 格式
2. options 只在选择题中出现
3. analysis 要详细，说明解题思路
4. 答案格式要规范
```

---

## 三、N8N 测试命令

```bash
# 基础测试
curl -X POST https://n8n.iyunxiao.com/webhook/ai_group/ai-question \
  -H "Content-Type: application/json" \
  -d '{
    "question_count": 2,
    "subject_name": "数学",
    "grade": "高一",
    "knowledge_point": "二次函数",
    "question_type": "选择题",
    "difficulty": "medium",
    "scenario": "quiz",
    "reference_question": {"content": "已知f(x)=x²-4x+3，求对称轴", "answer": "x=2"},
    "error_analysis": [{"error": "公式记忆错误", "frequency": "高"}]
  }'
```

---

## 四、变量处理代码（N8N Code 节点）

```javascript
// 处理参考题目
const refQuestion = $input.item.json.reference_question;
const refContent = refQuestion
  ? `内容：${refQuestion.content}\n答案：${refQuestion.answer}`
  : '无';

// 处理错误分析
const errors = $input.item.json.error_analysis || [];
const errorContent = errors.length > 0
  ? errors.map(e => `- ${e.error}（频率：${e.frequency}）`).join('\n')
  : '无';

// 处理场景指令
const scenario = $input.item.json.scenario || 'quiz';
let scenarioInstruction = '';

switch (scenario) {
  case 'quiz':
    scenarioInstruction = `## 场景要求：测验诊断

本次生成的题目用于快速诊断学生的薄弱点，请注意：

1. 题目要有诊断性，能暴露学生的知识盲区
2. 选择题的干扰项要精心设计，每个错误选项对应一种常见错误
3. 难度要有梯度，从易到难递进
4. 题目要能准确判断学生掌握程度`;
    break;

  case 'practice':
    scenarioInstruction = `## 场景要求：强化练习

本次生成的题目用于强化巩固特定技能，请注意：

1. 题目要聚焦于目标知识点，高度相关
2. 多道题目之间要有变式，但核心考点相同
3. 难度从易到难递进，逐步提升
4. 可以在解析中添加解题技巧和方法总结`;
    break;

  case 'exam':
    scenarioInstruction = `## 场景要求：综合考试

本次生成的题目用于综合考察学习效果，请注意：

1. 题目要覆盖知识点的各个方面
2. 难度分布要合理（易30%、中50%、难20%）
3. 解答题的解析要详细，便于评分
4. 题目要有区分度，能区分不同水平的学生`;
    break;

  default:
    scenarioInstruction = '';
}

return {
  json: {
    question_count: $input.item.json.question_count || 1,
    subject_name: $input.item.json.subject_name,
    grade: $input.item.json.grade,
    knowledge_point: $input.item.json.knowledge_point,
    question_type: $input.item.json.question_type || '选择题',
    difficulty: $input.item.json.difficulty || 'medium',
    scenario: scenario,
    scenario_instruction: scenarioInstruction,
    reference_question: refContent,
    error_analysis: errorContent
  }
};
```

---

## 五、输出解析代码（N8N Code 节点）

```javascript
// 解析模型输出
const output = $input.item.json.output;
const questions = JSON.parse(output);

return {
  json: {
    success: true,
    data: {
      questions: questions.questions.map((q, index) => ({
        id: `q_${Date.now()}_${index}`,
        ...q
      }))
    }
  }
};
```
