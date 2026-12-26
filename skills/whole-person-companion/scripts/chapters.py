"""Find public textbook sections by topic. No network, logs, or personal data."""
import argparse
import re
from pathlib import Path

INDEX = Path(__file__).resolve().parents[1] / "references" / "chapters.tsv"
BOOKS = ("KIN4370", "KINS1100", "Biomechanics", "HPE172", "Nutrition2e",
         "HPE295", "CollegeSuccess", "Nutrition2020")
TOPICS = {
    "解剖": "anatomy anatomical", "肌肉": "skeletal muscles contraction",
    "关节": "joints synovial", "肩": "shoulder scapula", "膝": "knee",
    "心率": "heart rate intensity", "有氧": "cardiorespiratory aerobic",
    "摄氧": "vo2peak oxygen", "血氧": "oxygen hemoglobin transport",
    "生物力学": "biomechanics", "力矩": "torque torques", "冲量": "impulse",
    "功率": "power", "测评": "assessment", "体测": "assessment testing",
    "体脂": "body composition", "柔韧": "flexibility", "拉伸": "stretching",
    "平衡训练": "balance core", "抗阻": "resistance", "力量训练": "resistance programming",
    "训练量": "training volume", "周期": "periodization", "间歇": "interval",
    "恢复": "recovery", "能量": "energy expenditure", "碳水": "carbohydrates",
    "蛋白": "protein proteins choices diet", "脂肪": "lipids fats", "铁": "iron",
    "钙": "calcium", "维生素": "vitamins", "镁": "magnesium",
    "补水": "water hydration electrolytes needs", "出汗": "sweat electrolytes",
    "运动营养": "sports nutrition athletes", "补剂": "supplements",
    "配餐": "myplate planner", "饮食": "diet dietary", "营养标签": "labels",
    "食品安全": "foodborne safety", "睡眠": "sleep", "熬夜": "sleep deprivation",
    "压力": "stress", "动机": "motivation", "习惯": "behavior modification",
    "拖延": "procrastination", "目标": "goals goal", "心理": "mental emotional",
}


def tokens(value):
    return set(re.findall(r"[a-z0-9]+", value.lower()))


def find(query, book=None):
    terms = tokens(query)
    for name, words in TOPICS.items():
        if name in query:
            terms.update(words.split())
    hits = []
    for line in INDEX.read_text(encoding="utf-8").splitlines():
        number, title, url, tags = line.split("\t")
        source = BOOKS[int(number)]
        if book and source != book:
            continue
        score = 5 * len(terms & tokens(title)) + len(terms & tokens(tags))
        if number == "7" and score:
            score -= 0.5
        if score or not query.strip():
            hits.append((score, source, title, url, tags != "-"))
    return sorted(hits, key=lambda row: -row[0])


def nutrition_sources(query):
    """Read the topic table separately from textbook coverage counts."""
    guide = INDEX.with_name("knowledge.md").read_text(encoding="utf-8")
    section = guide.split("## 营养专题检索\n", 1)[1].split("\n## ", 1)[0]
    for line in section.splitlines():
        if not line.startswith("| N"):
            continue
        code, tags, source, scope = map(str.strip, line.strip("|").split("|"))
        keys = [code, *tags.split()]
        if not query.strip() or any(
            re.search(r"(?<![a-z0-9])" + re.escape(key) + r"(?![a-z0-9])", query, re.I)
            if key.isascii() else key in query for key in keys
        ):
            yield code, source, scope


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="?", default="")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--book", choices=BOOKS)
    mode.add_argument("--nutrition", action="store_true", help="查营养专题、依据与限制")
    parser.add_argument("--limit", type=int, default=6)
    args = parser.parse_args()
    if args.nutrition:
        for row in nutrition_sources(args.query):
            print(*row, sep="\t")
        parser.exit()
    for _, source, title, url, indexed in find(args.query, args.book)[:max(0, args.limit)]:
        print(source, title, "正文索引" if indexed else "仅目录，需补核", url, sep="\t")
