#!/usr/bin/env python3
"""Meeting Summarizer - Generate structured meeting minutes"""

import argparse
import json
from datetime import datetime

def generate_minutes(topic, points, decisions, actions, participants=None):
    """Generate structured meeting minutes"""
    
    # Parse points
    points_list = [p.strip() for p in points.split(",") if p.strip()]
    
    # Parse decisions
    decisions_list = [d.strip() for d in decisions.split(",") if d.strip()]
    
    # Parse actions (format: "action@owner")
    actions_list = []
    for action in actions.split(","):
        if "@" in action:
            task, owner = action.rsplit("@", 1)
            actions_list.append({"task": task.strip(), "owner": owner.strip(), "status": "pending"})
        else:
            actions_list.append({"task": action.strip(), "owner": "TBD", "status": "pending"})
    
    minutes = {
        "meeting_date": datetime.now().strftime("%Y-%m-%d"),
        "topic": topic,
        "participants": participants or "未指定",
        "discussion_points": points_list,
        "decisions": decisions_list,
        "action_items": actions_list,
        "generated_at": datetime.now().isoformat()
    }
    
    return minutes

def format_minutes(minutes):
    """Format minutes for display"""
    lines = []
    lines.append("=" * 60)
    lines.append("📋 会议纪要")
    lines.append("=" * 60)
    lines.append(f"\n📅 日期: {minutes['meeting_date']}")
    lines.append(f"📝 主题: {minutes['topic']}")
    lines.append(f"👥 参与人: {minutes['participants']}")
    
    lines.append(f"\n{'='*60}")
    lines.append("💬 讨论要点")
    lines.append("-" * 60)
    for i, point in enumerate(minutes['discussion_points'], 1):
        lines.append(f"   {i}. {point}")
    
    lines.append(f"\n{'='*60}")
    lines.append("✅ 决议事项")
    lines.append("-" * 60)
    for i, decision in enumerate(minutes['decisions'], 1):
        lines.append(f"   {i}. {decision}")
    
    lines.append(f"\n{'='*60}")
    lines.append("📌 待办事项")
    lines.append("-" * 60)
    for i, action in enumerate(minutes['action_items'], 1):
        lines.append(f"   {i}. {action['task']}")
        lines.append(f"      负责人: {action['owner']} | 状态: {action['status']}")
    
    lines.append(f"\n{'='*60}")
    lines.append(f"✅ 纪要已生成")
    lines.append("=" * 60)
    
    return "\n".join(lines)

def main():
    parser = argparse.ArgumentParser(description="Meeting Summarizer")
    parser.add_argument("--topic", required=True, help="Meeting topic")
    parser.add_argument("--points", required=True, help="Discussion points (comma-separated)")
    parser.add_argument("--decisions", required=True, help="Decisions made (comma-separated)")
    parser.add_argument("--actions", required=True, help="Action items (format: task@owner,comma-separated)")
    parser.add_argument("--participants", help="Participants (optional)")
    
    args = parser.parse_args()
    
    minutes = generate_minutes(args.topic, args.points, args.decisions, args.actions, args.participants)
    
    print(format_minutes(minutes))
    
    # Save to file
    filename = f"meeting_minutes_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(minutes, f, ensure_ascii=False, indent=2)
    
    print(f"\n💾 纪要已保存: {filename}")

if __name__ == "__main__":
    main()
