---
name: meeting-summarizer
description: Meeting summary generator - input discussion points → output structured minutes with topic, key points, decisions, and action items
---

# Meeting Summarizer

Generate structured meeting minutes from discussion points.

## Input
- Meeting topic
- Discussion points (bullet list)
- Participants (optional)

## Output
- Structured minutes:
  - Meeting theme
  - Key discussion points
  - Decisions made
  - Action items with owners

## Constraints
- ❌ No real-time voice transcription
- ❌ No calendar integration
- ❌ No reminder notifications

## Usage
```bash
python3 scripts/meeting-summarizer.py --topic "项目评审" --points "讨论点1,讨论点2,讨论点3" --decisions "决议1" --actions "行动1@负责人"
```
