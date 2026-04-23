# 生成模型 User Prompt

```text
# 任务：生成 {question_count} 道 {subject_name} 题目

## 基本信息
- 学科：{subject_name}
- 年级：{grade}
- 知识点：{knowledge_point}
- 题型：{question_type}
- 难度：{difficulty}
- 场景：{scenario}

{scenario_instruction}

## 参考题目
{reference_question_content}

## 学生常见错误
{error_analysis_content}

## 输出格式

```json
{{
  "questions": [
    {{
      "content": "题目内容",
      "options": ["A: 选项1", "B: 选项2", "C: 选项3", "D: 选项4"],
      "answer": "A",
      "analysis": "详细解析，说明解题思路和过程"
    }}
  ]
}}
```

## 题型格式说明

### 选择题
```json
{{
  "content": "题目内容________",
  "options": ["A: 选项1", "B: 选项2", "C: 选项3", "D: 选项4"],
  "answer": "A",
  "analysis": "解析"
}}
```

### 填空题
```json
{{
  "content": "题目内容，需要填写____部分",
  "answer": "填空答案",
  "analysis": "解析"
}}
```

### 解答题
```json
{{
  "content": "题目内容",
  "answer": "最终答案",
  "analysis": "详细解题步骤和思路"
}}
```

## 示例

### 示例1：选择题

输入：
- 学科：数学，年级：高一，知识点：二次函数，题型：选择题，难度：中等

输出：
```json
{{
  "questions": [
    {{
      "content": "若二次函数 y = -x² + 6x - 8 的图像经过点 A(1, m)，则 m 的值为",
      "options": ["A: -3", "B: -1", "C: 1", "D: 3"],
      "answer": "A",
      "analysis": "将点 A(1, m) 的坐标代入函数解析式：当 x=1 时，y = -1² + 6×1 - 8 = -1 + 6 - 8 = -3，所以 m = -3。故选 A。"
    }}
  ]
}}
```

### 示例2：填空题

输入：
- 学科：数学，年级：高一，知识点：二次函数，题型：填空题，难度：简单

输出：
```json
{{
  "questions": [
    {{
      "content": "已知函数 f(x) = x² - 4x + 3，则 f(x) 的对称轴为______，顶点坐标为______。",
      "answer": "x=2；(2,-1)",
      "analysis": "对于二次函数 f(x) = ax² + bx + c，对称轴为 x = -b/(2a) = -(-4)/(2×1) = 2；顶点横坐标为 2，纵坐标为 f(2) = 2² - 4×2 + 3 = -1，所以顶点坐标为 (2, -1)。"
    }}
  ]
}}
```

### 示例3：解答题

输入：
- 学科：数学，年级：高一，知识点：二次函数，题型：解答题，难度：中等

输出：
```json
{{
  "questions": [
    {{
      "content": "已知二次函数 f(x) = x² - 4x + 3\\n（1）求函数的对称轴和顶点坐标；\\n（2）求函数与 x 轴的交点坐标。",
      "answer": "（1）对称轴：x=2，顶点坐标：(2, -1)\\n（2）交点为(1,0)和(3,0)",
      "analysis": "（1）对于 f(x) = ax² + bx + c，对称轴为 x = -b/(2a) = 2，顶点坐标为 (2, -1)\\n（2）令 f(x) = 0，得 x² - 4x + 3 = 0，解得 (x-1)(x-3) = 0，所以 x₁ = 1，x₂ = 3，交点为 (1, 0) 和 (3, 0)"
    }}
  ]
}}
```

## 注意事项
1. 必须输出纯 JSON 格式
2. content 中的换行用 \\n 表示
3. options 只在选择题中出现
4. answer 格式要规范（选择题是 A/B/C/D，填空题多个答案用分号分隔）
5. analysis 要详细，说明解题思路和关键步骤
```

---

## 变量映射表

| 变量 | 来源 | 默认值 |
|------|------|--------|
| `{question_count}` | 输入参数 | 1 |
| `{subject_name}` | 输入参数 | - |
| `{grade}` | 输入参数 | - |
| `{knowledge_point}` | 输入参数 | - |
| `{question_type}` | 输入参数 | 选择题 |
| `{difficulty}` | 输入参数 | medium |
| `{scenario}` | 输入参数 | quiz |
| `{scenario_instruction}` | 根据场景生成，见下方 | 场景指令 |
| `{reference_question_content}` | reference_question | "无" |
| `{error_analysis_content}` | error_analysis 数组 | "无" |

---

## 场景指令（scenario_instruction）

根据 `scenario` 参数动态生成以下指令：

### quiz（测验场景）
```text
## 场景要求：测验诊断

本次生成的题目用于快速诊断学生的薄弱点，请注意：

1. 题目要有诊断性，能暴露学生的知识盲区
2. 选择题的干扰项要精心设计，每个错误选项对应一种常见错误
3. 难度要有梯度，从易到难递进
4. 题目要能准确判断学生掌握程度
```

### practice（练习场景）
```text
## 场景要求：强化练习

本次生成的题目用于强化巩固特定技能，请注意：

1. 题目要聚焦于目标知识点，高度相关
2. 多道题目之间要有变式，但核心考点相同
3. 难度从易到难递进，逐步提升
4. 可以在解析中添加解题技巧和方法总结
```

### exam（考试场景）
```text
## 场景要求：综合考试

本次生成的题目用于综合考察学习效果，请注意：

1. 题目要覆盖知识点的各个方面
2. 难度分布要合理（易30%、中50%、难20%）
3. 解答题的解析要详细，便于评分
4. 题目要有区分度，能区分不同水平的学生
```

### 无场景/其他
```text
（不添加额外场景要求）
```

---

## 完整调用示例

```json
// 输入
{
  "question_count": 2,
  "subject_name": "数学",
  "grade": "高一",
  "knowledge_point": "二次函数的图像与性质",
  "question_type": "选择题",
  "difficulty": "medium",
  "scenario": "quiz",
  "reference_question": {
    "content": "已知函数 f(x) = x² - 4x + 3，求对称轴",
    "answer": "x=2",
    "analysis": "使用对称轴公式"
  },
  "error_analysis": [
    {"error": "公式记忆错误", "frequency": "高"}
  ]
}

// 输出
{
  "questions": [
    {
      "content": "若二次函数 y = -x² + 6x - 8 的图像经过点 A(1, m)，则 m 的值为",
      "options": ["A: -3", "B: -1", "C: 1", "D: 3"],
      "answer": "A",
      "analysis": "将点 A(1, m) 代入解析式计算..."
    },
    {
      "content": "二次函数 y = -2x² + 4x - 1 的开口方向和对称轴分别是",
      "options": ["A: 向上，x=1", "B: 向上，x=-1", "C: 向下，x=1", "D: 向下，x=-1"],
      "answer": "C",
      "analysis": "a=-2<0开口向下，对称轴x=-b/(2a)=1"
    }
  ]
}
```
