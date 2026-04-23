# 智能命题系统 - 提示词使用指南

## 📁 文件结构

```
prompts/
├── generator-system.md    # 生成模型 - System Prompt
├── generator-user.md      # 生成模型 - User Prompt 模板
├── validator-system.md    # 校验模型 - System Prompt
├── validator-user.md      # 校验模型 - User Prompt 模板
└── README.md             # 本文件
```

---

## 🎯 快速开始

### 1. 生成模型（用于生成题目）

**System Prompt**：直接使用 `generator-system.md` 中的内容

**User Prompt**：根据变量替换 `generator-user.md` 中的占位符

**主要变量**：
| 变量 | 说明 | 示例 |
|------|------|------|
| `{subject}` | 学科 | 数学 |
| `{grade}` | 年级 | 高一 |
| `{knowledge_point}` | 知识点 | 二次函数 |
| `{difficulty}` | 难度 | medium |
| `{question_config_detail}` | 题型配置 | 生成2道选择题和1道填空题 |
| `{scenario_prompt}` | 场景提示 | 见下文 |
| `{reference_question_info}` | 参考题目 | 可选 |
| `{error_analysis}` | 错误分析 | 可选 |

---

### 2. 校验模型（用于验证题目质量）

**System Prompt**：直接使用 `validator-system.md` 中的内容

**User Prompt**：根据变量替换 `validator-user.md` 中的占位符

**主要变量**：
| 变量 | 说明 | 示例 |
|------|------|------|
| `{subject}` | 学科 | 数学 |
| `{grade}` | 年级 | 高一 |
| `{knowledge_point}` | 知识点 | 二次函数 |
| `{difficulty}` | 难度 | medium |
| `{generated_questions_json}` | 待校验题目 | AI生成的JSON |
| `{reference_question_info}` | 参考题目 | 可选 |
| `{error_analysis}` | 错误分析 | 可选 |

---

## 📋 完整调用示例

### 示例1：基础选择题生成

**System**：
```
直接使用 generator-system.md 内容
```

**User**：
```
【角色定位】
你是一位资深命题专家，精通数学学科知识体系，熟悉高一课程标准和认知水平。

【任务目标】
根据提供的参考信息，生成符合要求的数学题目，要求：
1. 紧扣知识点：二次函数
2. 难度适配：medium
3. 题型匹配：生成1道选择题
4. 风格参考：借鉴参考题目的命题风格和表述方式
5. 避坑设计：针对学生常见错误设计干扰项或易错点

【输入信息】
学科：数学
年级：高一
目标知识点：二次函数
难度要求：medium

【题型配置】
生成1道选择题

【参考题目】（用于学习命题风格）
无

【学生常见错误分析】
无

...（后面接完整的输出格式要求和示例）
```

---

### 示例2：多题型+测验场景

**User**：
```
【角色定位】
你是一位资深命题专家，精通数学学科知识体系，熟悉高一课程标准和认知水平。

【任务目标】
根据提供的参考信息，生成符合要求的数学题目，要求：
1. 紧扣知识点：二次函数
2. 难度适配：按配置
3. 题型匹配：2道选择题、1道填空题
4. 风格参考：借鉴参考题目的命题风格和表述方式
5. 避坑设计：针对学生常见错误设计干扰项或易错点

【输入信息】
学科：数学
年级：高一
目标知识点：二次函数
难度要求：按配置

【题型配置】
生成2道选择题
生成1道填空题

【场景要求】
本次生成用于测验场景，目的是快速诊断学生的薄弱点。

特殊要求：
1. 题目要有诊断性，能暴露学生的知识盲区
2. 干扰项要精心设计，能映射到具体错误类型
3. 每道题的 trap_design 中要包含 wrong_options_mapping
4. 难度要有梯度，从易到难递进
5. 重点考察 开口方向、对称轴、顶点坐标 中的知识点

【参考题目】（用于学习命题风格）
无

【学生常见错误分析】
1. 概念错误：混淆开口方向与二次项系数符号
2. 公式错误：对称轴公式记忆错误
3. 计算错误：顶点坐标计算时符号出错

基于以上错误分析，请在命题时：
1. 在干扰项/易错点中融入这些错误类型
2. 考察学生容易混淆的概念
3. 设计能够检验这些错误理解的题目

...（后面接完整的输出格式要求和示例）
```

---

## 🔧 在 N8N 中使用

### 生成模型节点配置

1. **HTTP Request 节点**（调用生成模型）
   - Method: POST
   - URL: `https://api.mind.com/v1/chat/completions`
   - Body:
     ```json
     {
       "model": "doubao-seed-2.0-pro",
       "messages": [
         {
           "role": "system",
           "content": "这里放 generator-system.md 的内容"
         },
         {
           "role": "user",
           "content": "这里放替换变量后的 generator-user.md 内容"
         }
       ],
       "temperature": 0.7,
       "max_tokens": 4000
     }
     ```

2. **变量替换**（在 Code 节点中完成）
   ```javascript
   // 构建题型配置详情
   const questionConfig = $input.item.json.question_config || [];
   const configDetails = questionConfig.map(q =>
     `生成${q.count}道${q.difficulty || '默认'}难度的${q.type}`
   ).join('\n');

   // 构建场景提示
   let scenarioPrompt = '';
   const scenario = $input.item.json.scenario;
   if (scenario) {
     scenarioPrompt = `【场景要求】\n本次生成用于${scenario}场景...`;
   }

   // 构建参考题目信息
   const referenceQuestion = $input.item.json.reference_question;
   const referenceInfo = referenceQuestion ?
     `题目内容：${referenceQuestion.content}\n参考答案：${referenceQuestion.answer}` :
     '无';

   // 构建错误分析
   const errorAnalysis = $input.item.json.error_analysis || [];
   const errorInfo = errorAnalysis.map((e, i) =>
     `${i + 1}. ${e.error_type}：${e.description}`
   ).join('\n') || '无';

   return {
     json: {
       subject: $input.item.json.subject,
       grade: $input.item.json.grade,
       knowledge_point: $input.item.json.knowledge_point,
       difficulty: $input.item.json.difficulty || 'medium',
       question_config_detail: configDetails,
       scenario_prompt: scenarioPrompt,
       reference_question_info: referenceInfo,
       error_analysis: errorInfo
     }
   };
   ```

---

### 校验模型节点配置

1. **HTTP Request 节点**（调用校验模型）
   - Method: POST
   - URL: `https://api.mind.com/v1/chat/completions`
   - Body:
     ```json
     {
       "model": "glm-4.7",
       "messages": [
         {
           "role": "system",
           "content": "这里放 validator-system.md 的内容"
         },
         {
           "role": "user",
           "content": "这里放替换变量后的 validator-user.md 内容"
         }
       ],
       "temperature": 0.3,
       "max_tokens": 3000
     }
     ```

2. **变量替换**
   ```javascript
   const generatedQuestions = JSON.stringify($input.item.json.questions, null, 2);

   return {
     json: {
       subject: $input.item.json.subject,
       grade: $input.item.json.grade,
       knowledge_point: $input.item.json.knowledge_point,
       difficulty: $input.item.json.difficulty,
       generated_questions_json: generatedQuestions,
       reference_question_info: '无',
       error_analysis: '无'
     }
   };
   ```

---

## 📊 场景提示词详解

### 测验场景（Quiz）
```text
【场景要求】
本次生成用于测验场景，目的是快速诊断学生的薄弱点。

特殊要求：
1. 题目要有诊断性，能暴露学生的知识盲区
2. 干扰项要精心设计，能映射到具体错误类型
3. 每道题的 trap_design 中要包含 wrong_options_mapping
4. 难度要有梯度，从易到难递进
5. 重点考察 focus_points 中的知识点

适用题型：选择题、判断题
```

### 练习场景（Practice）
```text
【场景要求】
本次生成用于练习场景，目的是强化巩固特定技能。

特殊要求：
1. 题目要聚焦于目标技能，高度相关
2. 题目之间要有变式，但核心考点相同
3. 难度从易到难递进
4. 可以添加 blank_hints 或 steps 引导
5. 重点练习 target_skill

适用题型：填空题、计算题
```

### 考试场景（Exam）
```text
【场景要求】
本次生成用于考试场景，目的是综合考察学习效果。

特殊要求：
1. 题目要覆盖面广，知识点分布合理
2. 难度分布要合理（易3中5难2）
3. 解答题要有详细的 scoring_criteria
4. 题目之间要有区分度设计
5. 综合考查 knowledge_coverage 中的知识点

适用题型：全题型组合
```

---

## ⚠️ 注意事项

1. **提示词长度**：完整的提示词较长，建议使用支持长上下文的模型
2. **变量替换**：确保所有占位符都被正确替换
3. **JSON 格式**：要求模型输出使用 ```json 包裹，便于解析
4. **温度参数**：
   - 生成模型：0.7（更有创造性）
   - 校验模型：0.3（更稳定严谨）
5. **重试机制**：校验不通过时自动重试，最多3次

---

## 📈 质量评估标准

| 分数区间 | 等级 | 处理策略 |
|----------|------|----------|
| 90-100 | 优秀 | 直接使用 |
| 70-89 | 良好 | 可接受，标记建议 |
| 60-69 | 及格 | 需要修改，返回建议 |
| 0-59 | 不及格 | 自动重新生成 |

---

**更新日期**: 2025-03-05
**版本**: v2.1（多题型+场景支持版）
