"""Deterministic learning-plan selection. Generated content never implies mastery."""
import datetime as dt
import json
from pathlib import Path


def load_feedback(path):
    entries = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(entries, list):
        raise ValueError("feedback.json 必须是数组")
    for e in entries:
        if not isinstance(e, dict) or not isinstance(e.get("node_id"), str):
            raise ValueError("反馈需要 node_id")
        dt.date.fromisoformat(e["date"])
        if e.get("difficulty") not in ("偏浅", "适中", "偏难"):
            raise ValueError("反馈 difficulty 必须是偏浅、适中或偏难")
        if type(e.get("correct")) is not int or not 0 <= e["correct"] <= 3:
            raise ValueError("反馈 correct 必须为 0 至 3")
        if e.get("mastery", "待检验") not in ("待检验", "基本掌握", "深入掌握"):
            raise ValueError("反馈 mastery 无效")
    return entries


def identify(article, nodes):
    if article.get("node_id"):
        return article["node_id"]
    for node in nodes:
        if article.get("topic") in [node["topic"], *node.get("aliases", [])]:
            return node["id"]
    return None


def choose(nodes, articles, feedback, day):
    """Return one plan. Unassessed exposure permits progression, never marks mastery."""
    today = dt.date.fromisoformat(day)
    by_id = {n["id"]: n for n in nodes}
    if len(by_id) != len(nodes):
        raise ValueError("学习路线存在重复 id")
    for node in nodes:
        if any(p not in by_id for p in node["prerequisites"]):
            raise ValueError("学习路线存在未知前置节点")
    records = [a for a in articles if dt.date.fromisoformat(a["date"]) <= today]
    records.sort(key=lambda a: a["date"])
    exposed = {identify(a, nodes) for a in records if not a.get("review_kind")}
    exposed.discard(None)
    latest = {}
    for entry in sorted(feedback, key=lambda e: e["date"]):
        if entry["node_id"] not in by_id:
            raise ValueError("反馈引用未知节点 " + entry["node_id"])
        if dt.date.fromisoformat(entry["date"]) <= today:
            latest[entry["node_id"]] = entry
    weak = {k for k, e in latest.items() if e["difficulty"] == "偏难" or e["correct"] <= 1}

    def node_plan(node_id, kind="", feedback_date=""):
        n = by_id[node_id]
        suffix = {"remedial": "补充复习", "interval": "间隔复习", "extension": "工程延伸"}.get(kind, "")
        topic = n["topic"] + (f"·{suffix} {day}" if suffix else "")
        return dict(topic=topic, stage=n["stage"], node_id=node_id,
                    review_kind=kind, feedback_date=feedback_date,
                    mode="B" if kind else "A", urls=n["urls"], required=n.get("required", []))

    # A new weak assessment triggers one remedial article for that assessment.
    for node_id in sorted(weak, key=lambda k: latest[k]["date"]):
        date = latest[node_id]["date"]
        if node_id in exposed and not any(a.get("review_kind") == "remedial"
                and a.get("node_id") == node_id and a.get("feedback_date") == date for a in records):
            return node_plan(node_id, "remedial", date)

    # Six non-weekly articles followed by a synthesis article.
    since_weekly = 0
    for a in reversed(records):
        if a.get("review_kind") == "weekly" or a.get("topic", "").startswith("每周综合复习"):
            break
        since_weekly += 1
    if since_weekly >= 6:
        return dict(topic="每周综合复习 " + day, stage="综合复习", node_id="",
                    review_kind="weekly", feedback_date="", mode="B", urls=[])

    # Space case-based reviews by 14, 30, 60, then 90 days.
    for a in records:
        node_id = identify(a, nodes)
        if not node_id or a.get("review_kind") or node_id in weak:
            continue
        reviews = [r for r in records if r.get("review_kind") == "interval" and r.get("node_id") == node_id]
        delay = (14, 30, 60, 90)[min(len(reviews), 3)]
        last_date = reviews[-1]["date"] if reviews else a["date"]
        if (today - dt.date.fromisoformat(last_date)).days >= delay:
            return node_plan(node_id, "interval")

    def blocked(node_id, seen):
        if node_id in seen:
            raise ValueError("学习路线存在循环依赖")
        if node_id in weak:
            return True
        return any(blocked(p, seen | {node_id}) for p in by_id[node_id]["prerequisites"])

    for n in nodes:
        if n["id"] in exposed:
            continue
        if all(p in exposed and not blocked(p, set()) for p in n["prerequisites"]):
            plan = node_plan(n["id"])
            new_count = sum(not a.get("review_kind") and not a.get("topic", "").startswith("每周综合复习") for a in records)
            if new_count % 4 == 3:
                plan["mode"] = "B"
            return plan
    # Once the path is exhausted, revisit the least recently used eligible node
    # through a new engineering case. Explicitly weak prerequisites remain blocked.
    eligible = [n for n in nodes if n["id"] in exposed and not blocked(n["id"], set())]
    if eligible:
        def last_seen(n):
            return max((a["date"] for a in records if identify(a, nodes) == n["id"]), default="")
        return node_plan(min(eligible, key=last_seen)["id"], "extension")
    raise ValueError("没有可推进的节点，请补充学习反馈或扩展学习路线")
