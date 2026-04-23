# 三种应用场景配置方案

## 场景概述

智能命题系统支持三种核心应用场景，每种场景对题目的设计要求完全不同：

| 场景 | 目标 | 特点 | 题目要求 |
|------|------|------|----------|
| **测验** | 发现问题 | 诊断性评估 | 题目要有梯度，能区分水平，暴露薄弱点 |
| **练习** | 强化巩固 | 针对性训练 | 题目聚焦单一知识点，相似但有变化 |
| **考试** | 综合考察 | 全面性评估 | 题目全面覆盖，难度分布合理，有区分度 |

---

## 1️⃣ 测验场景（发现问题）

### 场景目标
通过诊断性评估，快速识别学生的知识薄弱点和常见错误类型。

### 题目设计原则

```
【梯度设计】
├── 基础题（30%）：检测基本概念是否掌握
├── 中档题（50%）：检测理解和应用能力
└── 拓展题（20%）：检测综合运用能力

【诊断性】
├── 干扰项设计要精准对应常见错误
├── 题目要能区分不同认知水平
└── 每题对应明确的知识点/能力点

【高效性】
├── 题型以选择题、判断题为主（便于快速批改）
├── 题量适中（10-20题）
└── 覆盖面要广，每个知识点都有对应题目
```

### 推荐题型分布
```json
{
  "scenario": "quiz",
  "question_config": [
    {"type": "选择题", "count": 8, "difficulty": "easy", "purpose": "基础诊断"},
    {"type": "选择题", "count": 10, "difficulty": "medium", "purpose": "能力检测"},
    {"type": "选择题", "count": 4, "difficulty": "hard", "purpose": "区分度"},
    {"type": "判断题", "count": 5, "difficulty": "medium", "purpose": "概念辨析"}
  ]
}
```

### 特殊要求
- **干扰项设计**：每个错误选项对应一种典型的错误类型
- **陷阱标记**：题目需要明确标注"本题考查XX错误类型"
- **诊断信息**：每题需要附带"做错说明XX方面薄弱"

### API 请求示例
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
      "开口方向与系数关系",
      "对称轴公式应用",
      "顶点坐标求解",
      "图像平移规律"
    ]
  },
  "error_analysis": [
    {
      "error_type": "概念错误",
      "description": "混淆开口方向与二次项系数符号"
    }
  ]
}
```

### 题目输出特点
```json
{
  "content": "题目内容...",
  "type": "选择题",
  "diagnostic_info": {
    "target_ability": "对称轴公式应用",
    "wrong_options_mapping": {
      "A": "正确",
      "B": "混淆公式：忘记负号",
      "C": "混淆公式：分子分母颠倒",
      "D": "计算错误：系数取错"
    },
    "weakness_indicator": "选B/C说明公式记忆不牢"
  }
}
```

---

## 2️⃣ 练习场景（强化巩固）

### 场景目标
针对特定知识点进行高强度、有针对性的重复训练，形成肌肉记忆。

### 题目设计原则

```
【聚焦性】
├── 题目高度聚焦单一知识点
├── 减少干扰因素，突出核心考点
└── 题目之间相似度60-80%

【渐进性】
├── 从简单到复杂
├── 从单一到综合
└── 从直接应用到变形运用

【重复性】
├── 同一考点不同角度重复出现
├── 核心步骤反复训练
└── 易错点多次强化
```

### 推荐题型分布
```json
{
  "scenario": "practice",
  "question_config": [
    {"type": "填空题", "count": 5, "difficulty": "easy", "purpose": "公式记忆"},
    {"type": "计算题", "count": 8, "difficulty": "medium", "purpose": "方法训练"},
    {"type": "计算题", "count": 5, "difficulty": "hard", "purpose": "综合运用"},
    {"type": "选择题", "count": 5, "difficulty": "medium", "purpose": "陷阱识别"}
  ]
}
```

### 特殊要求
- **知识点聚焦**：所有题目围绕同一核心知识点
- **变式设计**：同一知识点的不同表述形式
- **步骤拆解**：复杂题目提供分步提示
- **即时反馈**：每题附带详细的错题解析

### API 请求示例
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
      "标准形式y=ax²+bx+c",
      "配方后形式",
      "已知顶点求系数",
      "应用题形式"
    ]
  },
  "error_analysis": [
    {
      "error_type": "公式错误",
      "description": "顶点坐标公式记错"
    }
  ]
}
```

### 题目输出特点
```json
{
  "content": "求函数 y = x² - 6x + 5 的顶点坐标。",
  "type": "填空题",
  "practice_info": {
    "target_skill": "顶点坐标公式应用",
    "variation_type": "标准形式",
    "difficulty_level": 2,
    "sequence_number": 3,
    "hints": [
      "提示1：先确定a、b、c的值",
      "提示2：使用公式 x = -b/(2a)"
    ]
  }
}
```

---

## 3️⃣ 考试场景（综合考察）

### 场景目标
全面检验学生对章节/单元知识掌握情况，成绩要有区分度。

### 题目设计原则

```
【全面性】
├── 知识点覆盖率 > 90%
├── 不同认知层次（记忆、理解、应用、综合）
└── 重点知识占比高（60-70%）

【区分度】
├── 难度分布：易30% 中50% 难20%
├── 梯度明显，能拉开差距
└── 避免所有人得分相近

【规范性】
├── 题目表述严谨、无歧义
├── 答案唯一、评分标准明确
└── 符合考试规范和格式
```

### 推荐题型分布
```json
{
  "scenario": "exam",
  "question_config": [
    {"type": "选择题", "count": 8, "difficulty": "easy", "score": 4},
    {"type": "选择题", "count": 6, "difficulty": "medium", "score": 4},
    {"type": "选择题", "count": 2, "difficulty": "hard", "score": 4},
    {"type": "填空题", "count": 4, "difficulty": "easy", "score": 4},
    {"type": "填空题", "count": 3, "difficulty": "medium", "score": 4},
    {"type": "填空题", "count": 1, "difficulty": "hard", "score": 4},
    {"type": "解答题", "count": 2, "difficulty": "medium", "score": 10},
    {"type": "解答题", "count": 2, "difficulty": "hard", "score": 12}
  ],
  "total_score": 150,
  "time_limit_minutes": 120
}
```

### 特殊要求
- **双向细目表**：题目按知识点×认知层次分布
- **难度预估**：每题标注预期得分率
- **评分标准**：详细的分步评分标准
- **考试时长**：根据题目数量和难度建议

### API 请求示例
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
  }
}
```

### 题目输出特点
```json
{
  "content": "题目内容...",
  "type": "解答题",
  "exam_info": {
    "score": 12,
    "expected_time_minutes": 8,
    "expected_score_rate": 0.65,
    "knowledge_point": "二次函数应用",
    "cognitive_level": "synthesis",
    "scoring_details": {
      "setup": 3,
      "method": 4,
      "calculation": 3,
      "answer": 2
    }
  }
}
```

---

## 场景对比总结

| 维度 | 测验 | 练习 | 考试 |
|------|------|------|------|
| **主要目标** | 发现问题 | 强化巩固 | 综合考察 |
| **题目数量** | 10-20题 | 15-30题 | 20-30题 |
| **难度分布** | 梯度明显 | 从易到难 | 易3中5难2 |
| **题型偏好** | 选择/判断 | 填空/计算 | 全面组合 |
| **重复度** | 低 | 高（变式） | 低 |
| **覆盖面** | 多点浅尝 | 单点深入 | 全面覆盖 |
| **区分度** | 诊断性弱 | 不关注 | 强 |
| **反馈速度** | 快 | 即时 | 慢 |
| **评分重点** | 正确性 | 过程性 | 全面性 |

---

## 场景参数在 API 中的使用

### 请求格式
```json
{
  "subject": "数学",
  "grade": "高一",
  "knowledge_point": "二次函数",

  // 场景参数（新增）
  "scenario": "quiz",  // quiz / practice / exam
  "scenario_config": {
    // 场景特定配置
  },

  // 其他参数
  "question_config": [...],
  "error_analysis": [...]
}
```

### 场景配置选项

#### quiz（测验）
```json
{
  "purpose": "diagnostic",
  "difficulty_distribution": {"easy": 0.3, "medium": 0.5, "hard": 0.2},
  "focus_points": ["知识点1", "知识点2"],
  "diagnostic_granularity": "fine"
}
```

#### practice（练习）
```json
{
  "practice_mode": "intensive",  // intensive / spaced
  "target_skill": "具体技能",
  "intensity": "high",  // low / medium / high
  "progression": "easy_to_hard",
  "variations": ["变式1", "变式2"],
  "retry_count": 3
}
```

#### exam（考试）
```json
{
  "exam_type": "unit_test",  // unit_test / mid_term / final
  "total_score": 150,
  "time_limit": 120,
  "difficulty_distribution": {"easy": 0.3, "medium": 0.5, "hard": 0.2},
  "knowledge_coverage": ["知识点1", "知识点2"],
  "cognitive_levels": {"memory": 0.2, "understanding": 0.3, "application": 0.3, "synthesis": 0.2}
}
```

---

## 场景对提示词的影响

### 测验场景提示词要点
```
你正在生成一份诊断性测验，目标是发现学生的知识薄弱点。

【命题要求】
1. 题目要有梯度，能区分不同水平的学生
2. 干扰项要精准对应学生常见错误
3. 每题要明确考查的知识点/能力点
4. 题目要能暴露学生的典型错误类型

【输出要求】
在 trap_design 中必须包含：
- diagnostic_value：本题的诊断价值
- weakness_indicator：做错说明什么方面薄弱
```

### 练习场景提示词要点
```
你正在生成一份强化练习，目标是巩固学生对特定知识点的掌握。

【命题要求】
1. 所有题目聚焦于单一知识点
2. 题目之间要有变化，但核心考点相同
3. 从简单到复杂，循序渐进
4. 提供适当的提示和引导

【输出要求】
在 trap_design 中必须包含：
- practice_focus：本题训练的具体技能
- variation_type：本题的变式类型
- difficulty_progression：难度递进关系
```

### 考试场景提示词要点
```
你正在生成一份综合考试，目标是全面检验学生的学习效果。

【命题要求】
1. 题目要覆盖所有重要知识点
2. 难度分布合理：易30% 中50% 难20%
3. 要有区分度，能拉开学生差距
4. 评分标准要明确、可操作

【输出要求】
在 trap_design 中必须包含：
- expected_score_rate：预期得分率
- discrimination_index：区分度指标
- exam_purpose：本题在考试中的作用
```
