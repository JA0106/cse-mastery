"""Run with python3 check_questions.py from any directory."""
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def check(bank):
    questions = bank["questions"]
    ids, prompts = set(), set()
    topics = {lesson["id"]: lesson["subject"] for lesson in bank["lessons"]}
    for q in questions:
        key = q["id"]
        assert key and key not in ids, key
        ids.add(key)
        prompt = " ".join(q["prompt"].split()).casefold()
        assert prompt and prompt not in prompts, key
        prompts.add(prompt)
        assert topics[q["topic"]] == q["subject"], key
        options = [" ".join(s.split()).casefold() for s in q["options"]]
        assert all(options) and len(set(options)) == len(options) in (4, 5), key
        answer = q["answer"]
        assert type(answer) is int and 0 <= answer < len(options), key
        assert q["explanation"].strip(), key
        if q.get("choiceExplanations"):
            notes = q["choiceExplanations"]
            assert len(notes) == len(options) and all(notes), key
            assert notes[answer] == q["explanation"], key
        if q.get("kind") == "translation":
            assert q.get("equation") != q["options"][answer], key
        if prompt.startswith("pattern ") and "90°" in prompt:
            groups = q["prompt"].splitlines()[-1].split()
            groups = [g for g in groups if g != "|"]
            directions = "↑→↓←"
            start = directions.index(groups[0])
            step = (directions.index(groups[1][0]) - start) % 4
            assert step in (1, 3), key
            for i, group in enumerate(groups + [options[answer]]):
                assert group == directions[(start + step*i) % 4] * (1 + i % 3), key
        if prompt.startswith("five files at"):
            a, b, c, d, e, f = re.findall(r"\b[A-E]\b", q["prompt"].split("last. ", 1)[1])
            assert c == e and q["options"][answer] == "–".join([a,b,c,d,f]), key
    forms = Counter(q["mockForm"] for q in questions if q.get("mockForm"))
    assert forms == {i: 150 for i in range(1, 6)}, forms
    return {q["id"]: q["options"][q["answer"]] for q in questions}


if __name__ == "__main__":
    web = check(json.loads((ROOT / "data.json").read_text(encoding="utf-8")))
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    embedded = html.split('<script id="content" type="application/json">', 1)[1].split("</script>", 1)[0]
    standalone = check(json.loads(embedded))
    for key in web.keys() & standalone.keys():
        assert web[key] == standalone[key], key
    print(f"Checked {len(web)} server questions and {len(standalone)} standalone questions.")
