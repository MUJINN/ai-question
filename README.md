# AI Question Generation Workflow

An intelligent question generation system built on historical exam data and workflow orchestration. The project uses separate generation and validation stages, supports multiple question types, and applies quality scoring plus retry logic to improve output quality.

## What this project does

- Generates exam questions from subject, grade, and knowledge-point inputs
- Supports multiple question types in a single workflow
- Uses one model for generation and another for validation
- Scores generated questions across multiple quality dimensions
- Retries low-quality generations automatically
- Supports quiz, practice, and exam scenarios

## Why it matters

This project expands the portfolio beyond grading into assessment design. It shows how LLM workflows can be used not only to evaluate student work, but also to generate better educational content.

## Main workflow

```text
Webhook -> parameter validation -> generation model -> validation model -> quality score -> output
                                               \-> retry when quality is too low
```

## Main assets

- `智能命题-优化版.json`: main n8n workflow
- `智能命题.json`: earlier workflow version
- `docs/`: API spec, prompt design, deployment, scenarios, and tests
- `prompts/`: generation and validation prompt templates
- `fetch_questions.py`: supporting data utility

## Quick start

1. Import `智能命题-优化版.json` into n8n
2. Configure the required model credentials
3. Activate the workflow
4. Send a test request to the webhook

Example request:

```bash
curl -X POST <your-webhook-url> \
  -H "Content-Type: application/json" \
  -d '{
    "subject": "数学",
    "grade": "高一",
    "knowledge_point": "二次函数的图像与性质",
    "question_count": 1
  }'
```

## Key capabilities

- Multi-type question generation
- Generation + validation loop
- Quality scoring and retry strategy
- Scenario-aware workflow design
- Documentation-rich prompt engineering assets

## Notes

This public repository is a cleaned release version. Local test result outputs were excluded, while workflow files, prompts, and documentation were retained.
