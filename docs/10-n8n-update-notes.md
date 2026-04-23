# N8N 工作流更新说明

## 更新时间
2025-03-04

## 更新版本
v2.1 - 多题型+场景支持版

---

## 更新的节点

### 1. "提取并验证参数"节点
**更新内容**：添加场景参数支持
- 新增 `scenario` 参数：quiz / practice / exam
- 新增 `scenario_config` 参数：场景特定配置

### 2. "构建题型配置"节点
**更新内容**：添加场景信息处理
- 提取 scenario 和 scenario_config
- 生成场景相关的提示信息

### 3. "构建生成提示词"节点
**更新内容**：添加场景特定的提示词
- **测验场景**：诊断性、梯度设计、干扰项映射
- **练习场景**：聚焦性、变式重复、难度递进
- **考试场景**：全面性、区分度、评分标准

---

## 完整的数据流

```
Webhook 接收请求
    ↓
提取并验证参数（提取 scenario、scenario_config）
    ↓
构建题型配置（处理场景信息）
    ↓
构建生成提示词（根据场景添加特定要求）
    ↓
生成题目（doubao模型）
    ↓
解析生成结果
    ↓
构建校验提示词
    ↓
校验题目质量（glm-4.7模型）
    ↓
解析校验结果
    ↓
检查校验是否通过
    ↓
格式化响应
```

---

## 支持的请求参数

### 基础参数（必填）
```json
{
  "subject": "数学",
  "grade": "高一",
  "knowledge_point": "二次函数"
}
```

### 场景参数（可选）
```json
{
  "scenario": "quiz",
  "scenario_config": {
    "purpose": "diagnostic",
    "focus_points": ["开口方向", "对称轴"]
  }
}
```

### 题型配置（可选）
```json
{
  "question_config": [
    {"type": "选择题", "count": 2, "difficulty": "medium"},
    {"type": "填空题", "count": 1, "difficulty": "easy"}
  ]
}
```

---

## 测试命令

### 测试1：基础请求（无场景）
```bash
curl -X POST https://n8n.iyunxiao.com/webhook/ai_group/ai-question \
  -H "Content-Type: application/json" \
  -d '{
    "subject": "数学",
    "grade": "高一",
    "knowledge_point": "二次函数"
  }'
```

**预期结果**：生成1道默认选择题

---

### 测试2：多题型请求
```bash
curl -X POST https://n8n.iyunxiao.com/webhook/ai_group/ai-question \
  -H "Content-Type: application/json" \
  -d '{
    "subject": "数学",
    "grade": "高一",
    "knowledge_point": "二次函数",
    "question_count": 2,
    "question_types": ["选择题", "填空题"]
  }'
```

**预期结果**：生成1道选择题+1道填空题

**关键检查**：
- 选择题包含 `options` 字段
- 填空题包含 `blank_count` 字段，不包含 `options`

---

### 测试3：测验场景
```bash
curl -X POST https://n8n.iyunxiao.com/webhook/ai_group/ai-question \
  -H "Content-Type: application/json" \
  -d '{
    "subject": "数学",
    "grade": "高一",
    "knowledge_point": "二次函数",
    "scenario": "quiz",
    "scenario_config": {
      "purpose": "diagnostic",
      "focus_points": ["开口方向", "对称轴", "顶点坐标"]
    },
    "question_config": [
      {"type": "选择题", "count": 2},
      {"type": "判断题", "count": 1}
    ]
  }'
```

**预期结果**：
- 生成2道选择题+1道判断题
- 题目有诊断性设计
- 干扰项能暴露常见错误

---

### 测试4：练习场景
```bash
curl -X POST https://n8n.iyunxiao.com/webhook/ai_group/ai-question \
  -H "Content-Type: application/json" \
  -d '{
    "subject": "数学",
    "grade": "高一",
    "knowledge_point": "顶点坐标求解",
    "scenario": "practice",
    "scenario_config": {
      "practice_mode": "intensive",
      "target_skill": "顶点坐标公式应用"
    },
    "question_config": [
      {"type": "填空题", "count": 2},
      {"type": "计算题", "count": 1}
    ]
  }'
```

**预期结果**：
- 题目聚焦于顶点坐标求解
- 难度从易到难递进
- 题目之间有变化但核心相同

---

### 测试5：考试场景
```bash
curl -X POST https://n8n.iyunxiao.com/webhook/ai_group/ai-question \
  -H "Content-Type: application/json" \
  -d '{
    "subject": "数学",
    "grade": "高一",
    "knowledge_point": "二次函数全章",
    "scenario": "exam",
    "scenario_config": {
      "exam_type": "unit_test",
      "total_score": 150,
      "time_limit": 120
    },
    "question_config": [
      {"type": "选择题", "count": 3, "difficulty": "easy"},
      {"type": "选择题", "count": 2, "difficulty": "medium"},
      {"type": "填空题", "count": 1, "difficulty": "medium"},
      {"type": "解答题", "count": 1, "difficulty": "hard"}
    ]
  }'
```

**预期结果**：
- 题目覆盖面广
- 难度分布合理
- 解答题有详细的评分标准

---

## 常见问题排查

### 问题1：填空题包含了 options 字段
**原因**：模型没有遵循"根据题型只添加对应字段"的指令
**解决**：在提示词中强调，或在解析时根据 type 字段删除不必要的字段

### 问题2：场景参数被忽略
**原因**：scenario 或 scenario_config 参数未正确传递
**解决**：检查 "提取并验证参数" 节点的 assignments 配置

### 问题3：校验总是不通过
**原因**：校验提示词可能需要调整
**解决**：查看 "构建校验提示词" 节点，调整评分标准

### 问题4：JSON 解析失败
**原因**：模型输出格式不规范
**解决**：查看 "解析生成结果" 节点的错误处理逻辑

---

## 导入步骤

1. 打开 N8N 界面
2. 点击 "Import Workflow"
3. 选择文件：[智能命题-优化版.json](../智能命题-优化版.json)
4. 配置 Mind API 凭证
5. 激活工作流
6. 使用上面的测试命令进行测试

---

## 后续优化建议

1. **提示词迭代**：根据实际生成效果调整提示词
2. **场景扩展**：可以添加更多场景（如：作业、竞赛等）
3. **题型扩展**：支持更多题型（如：作图题、实验题等）
4. **性能优化**：添加缓存机制，减少重复生成
5. **质量监控**：添加日志记录和统计分析
