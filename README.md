# 智能命题系统

基于历史考试数据，利用大模型自动生成高质量考试题目的 N8N 工作流系统。

## 📋 项目概述

### 核心功能
- **多题型支持**：支持选择题、填空题、解答题、证明题、计算题、判断题等多种题型
- **智能生成**：根据知识点、难度要求、参考题目自动生成新题目
- **质量校验**：使用专门的大模型对生成题目进行多维度质量评估
- **错误规避**：基于学生常见错误分析，针对性设计题目陷阱
- **自动重试**：校验不通过时自动重新生成，确保题目质量

### 技术架构
```
Webhook → 参数验证 → 生成模型(doubao) → 校验模型(glm-4.7) → 质量评分 → 输出
                                    ↓
                              不通过时重试
```

---

## 📁 项目结构

```
ai-question/
├── 智能命题.json                    # 原始工作流（基础版）
├── 智能命题-优化版.json              # 优化后的完整工作流 v2（多题型+场景支持）
└── docs/
    ├── 01-api-spec.md              # API 接口规范（多题型+场景）
    ├── 02-prompt-generator.md      # 生成模型提示词模板（多题型）
    ├── 03-prompt-validator.md      # 校验模型提示词模板（多题型）
    ├── 04-test-data.md             # 测试数据和用例
    ├── 05-deployment-guide.md      # 部署指南
    ├── 06-multi-question-types.md  # 多题型支持方案详解
    ├── 07-multi-type-test-cases.md # 多题型测试用例
    ├── 08-scenario-config.md       # 三种场景配置方案
    └── 09-scenario-test-cases.md   # 三种场景测试用例
```

---

## 🚀 快速开始

### 1. 导入工作流到 N8N
```bash
# 在 N8N 界面中选择：Import Workflow
# 选择文件：智能命题-优化版.json
```

### 2. 配置 API 凭证
- 配置 Mind API 密钥
- 验证连接

### 3. 激活工作流
- 切换工作流状态为 Active
- 记录 Webhook URL

### 4. 发送测试请求

#### 简单模式（默认选择题）
```bash
curl -X POST https://n8n.iyunxiao.com/webhook/ai_group/ai-question \
  -H "Content-Type: application/json" \
  -d '{
    "subject": "数学",
    "grade": "高一",
    "knowledge_point": "二次函数的图像与性质",
    "question_count": 1
  }'
```

#### 多题型模式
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

---

## 📖 详细文档

| 文档 | 说明 |
|------|------|
| [API 接口规范](docs/01-api-spec.md) | 请求/响应格式、参数定义、错误码（支持多题型） |
| [生成模型提示词](docs/02-prompt-generator.md) | 命题专家角色设定、输出规范、Few-Shot 示例（多题型） |
| [校验模型提示词](docs/03-prompt-validator.md) | 质量评估维度、评分标准、输出规范（多题型） |
| [测试数据用例](docs/04-test-data.md) | 完整的测试请求示例和预期响应 |
| [部署指南](docs/05-deployment-guide.md) | N8N 导入、配置、调试、优化建议 |
| [多题型支持方案](docs/06-multi-question-types.md) | 多题型 JSON 结构设计和字段说明 |
| [多题型测试用例](docs/07-multi-type-test-cases.md) | 针对各种题型的专项测试用例 |
| [场景配置方案](docs/08-scenario-config.md) | 测验/练习/考试三种场景详解 |
| [场景测试用例](docs/09-scenario-test-cases.md) | 三种场景的完整测试用例 |

---

## 💡 核心特性

### 1. 多题型支持
支持 6 种题型，每种题型有专属字段：

| 题型 | 专属字段 | 说明 |
|------|----------|------|
| 选择题 | `options` (A/B/C/D) | 标准化选项，自动批改 |
| 填空题 | `blank_count`, `blank_hints` | 空的数量和可选提示 |
| 解答题 | `steps`, `scoring_criteria` | 解题步骤和分步评分标准 |
| 计算题 | `steps`, `scoring_criteria` | 计算过程和评分 |
| 证明题 | `proof_outline`, `key_steps` | 证明思路和关键步骤 |
| 判断题 | `answer` (正确/错误) | 明确判断 |

### 2. 双模型协作
- **生成模型**（doubao-seed-2.0-pro）：专注创意生成，temperature=0.7
- **校验模型**（glm-4.7）：专注质量评估，temperature=0.3

### 3. 四维质量评估
| 维度 | 权重 | 评估内容 |
|------|------|----------|
| 科学性 | 30% | 知识点准确性、概念规范性 |
| 准确性 | 25% | 表述清晰度、答案唯一性 |
| 适切性 | 25% | 难度匹配度、年级适配性 |
| 完整性 | 20% | 要素齐全、解析完整 |

### 4. 智能重试机制
```
综合得分 >= 90 → 直接使用
70-89 分 → 标记建议，可接受
< 70 分 → 自动重试（最多3次）
```

### 5. 错误驱动设计
- 基于学生真实错误分析
- 在干扰项中融入常见错误类型
- 设计针对性陷阱选项

### 6. 三种应用场景
支持不同教学场景的命题需求：

| 场景 | 目标 | 特点 | 适用题型 |
|------|------|------|----------|
| **测验 (quiz)** | 发现问题 | 诊断性、梯度设计 | 选择题、判断题 |
| **练习 (practice)** | 强化巩固 | 聚焦性、变式重复 | 填空题、计算题 |
| **考试 (exam)** | 综合考察 | 全面性、区分度 | 全题型组合 |

---

## 📊 API 请求示例

### 简单模式（指定题型列表）
```json
{
  "subject": "数学",
  "grade": "高一",
  "knowledge_point": "二次函数的图像与性质",
  "question_count": 3,
  "question_types": ["选择题", "填空题"]
}
```

### 高级模式（精确配置）
```json
{
  "subject": "数学",
  "grade": "高一",
  "knowledge_point": "二次函数的图像与性质",
  "question_config": [
    {
      "type": "选择题",
      "count": 2,
      "difficulty": "medium"
    },
    {
      "type": "填空题",
      "count": 1,
      "difficulty": "easy"
    },
    {
      "type": "解答题",
      "count": 1,
      "difficulty": "medium"
    }
  ]
}
```

### 带参考题目和错误分析
```json
{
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
      "error_type": "概念理解错误",
      "description": "学生对二次函数开口方向与系数关系的理解不清晰"
    }
  ]
}
```

### 最小请求（默认选择题）
```json
{
  "subject": "数学",
  "grade": "高一",
  "knowledge_point": "二次函数的图像与性质"
}
```

### 测验场景（发现问题）
```json
{
  "subject": "数学",
  "grade": "高一",
  "knowledge_point": "二次函数",
  "scenario": "quiz",
  "scenario_config": {
    "purpose": "diagnostic",
    "focus_points": ["开口方向", "对称轴", "顶点坐标"]
  }
}
```

### 练习场景（强化巩固）
```json
{
  "subject": "数学",
  "grade": "高一",
  "knowledge_point": "二次函数顶点坐标求解",
  "scenario": "practice",
  "scenario_config": {
    "practice_mode": "intensive",
    "target_skill": "顶点坐标公式应用"
  }
}
```

### 考试场景（综合考察）
```json
{
  "subject": "数学",
  "grade": "高一",
  "knowledge_point": "二次函数全章",
  "scenario": "exam",
  "scenario_config": {
    "exam_type": "unit_test",
    "total_score": 150,
    "time_limit": 120
  }
}
```

---

## 🎯 使用场景

1. **题库扩充**：基于现有题目快速生成同类题目
2. **个性化练习**：根据学生薄弱点生成针对性题目
3. **试卷组卷**：按知识点和难度要求批量生成题目
4. **错题巩固**：基于错题数据生成变式练习

---

## ⚙️ 配置说明

### 基础参数（必填）
- `subject`: 学科（数学、物理、化学等）
- `grade`: 年级（小学/初中/高中 + 具体年级）
- `knowledge_point`: 目标知识点

### 场景参数（可选）
- `scenario`: 应用场景
  - `quiz`: 测验（发现问题）
  - `practice`: 练习（强化巩固）
  - `exam`: 考试（综合考察）
- `scenario_config`: 场景特定配置

### 题型配置（二选一）

**方式一：简单模式**
- `question_count`: 总数量（1-10）
- `question_types`: 题型列表，如 ["选择题", "填空题"]

**方式二：高级模式（推荐）**
- `question_config`: 数组，每项包含 type、count、difficulty

### 可选参数
- `difficulty`: 默认难度（easy/medium/hard）
- `reference_question`: 参考题目（用于学习风格）
- `error_analysis`: 学生错误分析数组

### 支持的题型
- 选择题
- 填空题
- 解答题
- 证明题
- 计算题
- 判断题

### 质量阈值
在 [智能命题-优化版.json](智能命题-优化版.json) 中可调整：
- 重试次数：当前 3 次
- 通过阈值：当前 70 分
- 优秀阈值：当前 90 分

---

## 🔧 维护和优化

### 日常维护
- 监控 API 调用成本
- 查看执行日志和失败率
- 收集用户反馈

### 提示词优化
- 根据学科特点定制提示词
- 添加更多 Few-Shot 示例
- 调整输出约束条件

### 功能扩展
- 支持更多题型
- 添加题目去重功能
- 集成知识点数据库
- 导出为 PDF/Word 格式

---

## 📈 性能指标

| 指标 | 目标值 |
|------|--------|
| 单题生成时间 | < 5 秒 |
| 校验通过率 | > 80% |
| 质量平均分 | > 85 分 |
| 重试成功率 | > 60% |

---

## 🤝 贡献指南

欢迎提交以下内容：
- Bug 报告
- 功能建议
- 提示词优化
- 测试用例

---

## 📄 许可证

MIT License

---

## 📞 联系方式

如有问题，请查阅：
1. [部署指南](docs/05-deployment-guide.md) 的常见问题部分
2. N8N 执行日志
3. 各模型的 API 调用记录

---

**更新日期**: 2025-03-04
**版本**: v2.1（多题型+场景支持版）
