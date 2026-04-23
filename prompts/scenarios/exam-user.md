# 考试场景（Exam）- User Prompt 模板

```text
# 任务：生成考试题目

## 基本信息
- 学科：{subject_name}
- 年级：{grade}
- 知识点：{knowledge_point}
- 题目配置：{question_config}
- 总题量：{question_count}
- 考试信息：总分{total_score}分，时间{time_limit}分钟

## 考试场景要求

本次生成的题目用于综合考察学习效果，请遵循以下原则：

### 1. 全面性设计
题目要覆盖知识点的不同层次：
- **记忆层**：基本概念、公式、定理（30%）
- **理解层**：概念辨析、性质应用（30%）
- **应用层**：解题方法、计算技巧（25%）
- **综合层**：多知识点综合、创新思维（15%）

### 2. 区分度设计
题目要有区分度：
- **容易题**（30%）：基础题，大多数学生能做对
- **中档题**（50%）：常规题，需要一定思考
- **困难题**（20%）：压轴题，区分优秀学生

### 3. 规范性设计
解答题要有评分标准：
- 明确分步给分点
- 每步有明确分值
- 便于教师评分

### 4. 平衡性设计
- 知识点覆盖要全面
- 难度分布要合理
- 题型要多样化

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
      "options": ["A:...", "B:...", "C:...", "D:..."],
      "answer": "答案",
      "analysis": "详细解析",
      "score": 4,
      "difficulty": "easy",
      "cognitive_level": "understanding"
    }}
  ]
}}
```

## 题型格式

### 选择题（含分值和认知层次）
```json
{{
  "content": "题目内容",
  "options": ["A:...", "B:...", "C:...", "D:..."],
  "answer": "A",
  "analysis": "解析",
  "score": 4,
  "difficulty": "medium",
  "cognitive_level": "application"
}}
```

### 填空题（含分值）
```json
{{
  "content": "题目内容",
  "answer": "答案",
  "analysis": "解析",
  "score": 4,
  "difficulty": "easy"
}}
```

### 解答题（含评分标准）
```json
{{
  "content": "题目内容（可含多问）",
  "answer": "答案",
  "analysis": "详细解题过程",
  "score": 12,
  "difficulty": "hard",
  "scoring_criteria": {{
    "步骤1": {{"score": 3, "description": "正确使用公式"}},
    "步骤2": {{"score": 4, "description": "计算正确"}},
    "步骤3": {{"score": 3, "description": "答案正确"}},
    "步骤4": {{"score": 2, "description": "书写规范"}}
  }}
}}
```

## 示例

### 示例1：考试场景 - 多题型组合

输入：
- 学科：数学，年级：高一，知识点：二次函数全章
- 题目配置：选择题×2（易1、中1），填空题×1（中），解答题×1（难）

输出：
```json
{{
  "questions": [
    {{
      "content": "二次函数 y = -2x² + 4x - 1 的开口方向是",
      "options": ["A: 向上", "B: 向下", "C: 先上后下", "D: 先下后上"],
      "answer": "B",
      "analysis": "a=-2<0，开口向下",
      "score": 4,
      "difficulty": "easy",
      "cognitive_level": "memory"
    }},
    {{
      "content": "已知二次函数顶点为(1, -2)，且经过点(0, 0)，则函数解析式为",
      "options": ["A: y=x²-2x", "B: y=x²-2", "C: y=2x²-4x", "D: y=-2x²+4x"],
      "answer": "D",
      "analysis": "顶点式y=a(x-1)²-2，过(0,0)得a=2，故y=2(x-1)²-2=2x²-4x",
      "score": 4,
      "difficulty": "medium",
      "cognitive_level": "application"
    }},
    {{
      "content": "函数 f(x) = x² - 4x + 3 的对称轴为______，顶点坐标为______。",
      "answer": "x=2；(2,-1)",
      "analysis": "对称轴x=-b/(2a)=2，顶点(2,-1)",
      "score": 4,
      "difficulty": "medium"
    }},
    {{
      "content": "已知二次函数 f(x) = x² - 2mx + m² + 2\\n（1）求函数图像的对称轴和顶点坐标（用含 m 的式子表示）；\\n（2）若函数图像与 x 轴有交点，求 m 的取值范围。",
      "answer": "（1）对称轴x=m，顶点(m,2)；（2）无实数m使图像与x轴有交点",
      "analysis": "（1）对称轴x=m，顶点纵坐标f(m)=m²-2m²+m²+2=2\\n（2）Δ=4m²-4(m²+2)=-8<0，无实根",
      "score": 12,
      "difficulty": "hard",
      "scoring_criteria": {{
        "对称轴公式": {{"score": 2, "description": "正确使用对称轴公式"}},
        "顶点坐标": {{"score": 2, "description": "正确计算顶点坐标"}},
        "判别式": {{"score": 3, "description": "正确计算判别式"}},
        "结论": {{"score": 3, "description": "得出正确结论"}},
        "书写": {{"score": 2, "description": "书写规范"}}
      }}
    }}
  ]
}}
```

## 注意事项
1. 确保难度分布符合要求（易30%、中50%、难20%）
2. 解答题必须包含详细的评分标准
3. 题目要有区分度，能区分不同水平的学生
4. 知识点覆盖要全面
5. 可以在解析中标注认知层次：memory、understanding、application、synthesis
```
