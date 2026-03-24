# Meeting Summarizer - 会议纪要助手

输入会议要点 → 输出结构化纪要

## Quick Start

```bash
python3 scripts/meeting-summarizer.py \
  --topic "项目评审" \
  --points "进度延迟原因,资源需求,下阶段计划" \
  --decisions "延期两周,增加2人" \
  --actions "更新计划@张三,申请资源@李四"
```

## Output
- 会议主题
- 讨论要点
- 决议事项
- 待办清单（含负责人）
