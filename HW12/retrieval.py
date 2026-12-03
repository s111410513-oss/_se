from pathlib import Path
import re

KNOWLEDGE_DIR = Path(__file__).parent / "knowledge"


def search_knowledge(query, top_k=3):
    """以簡易關鍵字重疊檢索本機文字文件；教學用途，非向量搜尋。"""
    if not isinstance(query, str) or not query.strip():
        return []

    query_words = set(re.findall(r"[\w\u4e00-\u9fff]+", query.lower()))
    results = []

    if not KNOWLEDGE_DIR.exists():
        return results

    for path in KNOWLEDGE_DIR.glob("*.txt"):
        try:
            content = path.read_text(encoding="utf-8")
        except OSError:
            continue

        for paragraph in content.split("\n"):
            paragraph = paragraph.strip()
            if not paragraph:
                continue

            words = set(re.findall(r"[\w\u4e00-\u9fff]+", paragraph.lower()))
            score = len(query_words & words)
            if score > 0:
                results.append({
                    "file": path.name,
                    "text": paragraph,
                    "score": score
                })

    results.sort(key=lambda item: item["score"], reverse=True)
    return results[:top_k]
