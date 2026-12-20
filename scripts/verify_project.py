"""Audit the executed CS405PC notebook and its matching HTML and coverage table."""

import re
from collections import Counter
from pathlib import Path

import nbformat
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
STEM = "student_performance_ml"
EXPECTED = {f"U{unit}.{i}" for unit, size in [(1, 24), (2, 20)] for i in range(1, size + 1)}


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def inspect_notebook(book):
    nbformat.validate(book)
    current = 0
    sections, ids, locations, images, figure_paths = [], [], {}, [], []
    visible = {}
    count = 0
    for i, cell in enumerate(book.cells):
        if cell.cell_type == "markdown":
            match = re.match(r"^## §(\d+) - ", cell.source)
            if match:
                current = int(match[1])
                sections.append(current)
                require(
                    cell.source.splitlines()[1].startswith("Syllabus topics covered:"),
                    f"§{current} heading",
                )
            for line in cell.source.splitlines():
                if line.startswith("Syllabus topics covered:"):
                    topics = re.findall(r"\bU\d+\.\d+\b", line)
                    ids.extend(topics)
                    locations.update(dict.fromkeys(topics, current))
            continue
        require(cell.cell_type == "code", f"Unexpected cell type at {i}")
        count += 1
        require(cell.execution_count == count, f"Missing or out-of-order execution at cell {i}")
        cell_figs = re.findall(r'save_fig\([^,]+,\s*"(fig_[^"]+)"', cell.source)
        before = len(images)
        evidence = []
        for output in cell.outputs:
            require(output.output_type != "error", f"Cell {i} raised an exception")
            data = output.get("data", {})
            if "image/png" in data:
                images.append(data["image/png"].strip())
                evidence.append("image/png")
            if output.get("name") != "stderr":
                evidence.extend([output.get("text", ""), data.get("text/plain", "")])
        require(len(images) - before == len(cell_figs), f"Inline vs saved figure count in cell {i}")
        figure_paths += [ROOT / "outputs" / "figures" / (f + ".png") for f in cell_figs]
        visible[i] = (current, "\n".join(evidence).strip())
    require(sections == list(range(1, 13)), f"Bad section sequence {sections}")
    duplicates = [x for x, n in Counter(ids).items() if n > 1]
    require(
        set(ids) == EXPECTED and not duplicates,
        f"Missing {EXPECTED - set(ids)}, extra {set(ids) - EXPECTED}, repeated {duplicates}",
    )
    require(len(images) == len(set(figure_paths)) == 26, "Expected 26 distinct figures")
    for path in figure_paths:
        require(path.is_file() and path.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"), str(path))
    return count, images, locations, visible


def check_coverage(locations, visible):
    report = (ROOT / "docs/COVERAGE.md").read_text(encoding="utf-8")
    seen = set()
    statuses = Counter()
    for row in report.splitlines():
        if not row.startswith("| U"):
            continue
        topic, title, status, meaningful, ref, evidence, note, marker = (
            field.strip() for field in row.strip("|").split("|")
        )
        require(topic in EXPECTED - seen, f"Duplicate or unknown row {topic}")
        seen.add(topic)
        require(title and meaningful and evidence and note and marker, f"Incomplete row for {topic}")
        require(status in {"Covered", "Partial", "Missed"}, f"Invalid status for {topic}")
        statuses[status] += 1
        match = re.fullmatch(r"§(\d+) / (\d+)", ref)
        require(match, f"Bad section and cell reference for {topic}")
        section, i = map(int, match.groups())
        cell_section, text = visible[i]
        require(section == cell_section == locations[topic], f"Wrong section for {topic}")
        require(marker in text, f"Missing visible evidence for {topic} in cell {i}: {marker}")
    require(seen == EXPECTED, f"Missing coverage rows {EXPECTED - seen}")
    for status in ["Covered", "Partial", "Missed"]:
        require(f"{statuses[status]} {status}" in report, f"Wrong summary for {status}")
    return statuses


def check_beginner():
    book = nbformat.read(ROOT / "notebooks/01_ml_basics.ipynb", as_version=4)
    nbformat.validate(book)
    classes = []
    evidence = {}
    for i, cell in enumerate(book.cells):
        if cell.cell_type == "markdown":
            heading = re.match(r"^## Class (\d+) ", cell.source)
            if heading:
                classes.append(int(heading[1]))
            continue
        require(cell.execution_count == len(evidence) + 1, f"Beginner execution order at {i}")
        parts = []
        for output in cell.outputs:
            require(output.output_type != "error", f"Beginner error at {i}")
            if output.get("name") == "stderr":
                continue
            data = output.get("data", {})
            parts.extend([output.get("text", ""), data.get("text/plain", "")])
            if data.get("image/png"):
                parts.append("image/png")
        evidence[i] = (len(classes), "\n".join(parts))
    require(classes == list(range(1, 7)), f"Unexpected classes {classes}")
    seen = set()
    for line in (ROOT / "docs/BEGINNER_COVERAGE.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("| U"):
            topic, title, lesson, index, marker = map(str.strip, line.strip("|").split("|"))
            require(topic in EXPECTED - seen and title and marker, f"Invalid beginner row {topic}")
            actual, text = evidence[int(index)]
            require(actual == int(lesson) and marker in text, f"Check beginner evidence for {topic}")
            seen.add(topic)
    require(seen == EXPECTED, f"Missing beginner topics {EXPECTED - seen}")
    print(f"Beginner lab passed. 6 classes, {len(evidence)} code cells, {len(seen)} topics")


def main():
    check_beginner()
    book = nbformat.read(ROOT / "notebooks" / (STEM + ".ipynb"), as_version=4)
    count, images, locations, visible = inspect_notebook(book)
    statuses = check_coverage(locations, visible)
    profile = (ROOT / "data/DATASET_PROFILE.md").read_text(encoding="utf-8")
    require(
        "MOD = COMP" in profile and "MOD dataset in use: COMP" in visible[6][1],
        "This audit requires the shipped mathematics cohort. Re-audit if MOD changes.",
    )
    html = BeautifulSoup((ROOT / "reports" / (STEM + ".html")).read_text(encoding="utf-8"), "html.parser")
    require(len(html.select(".jp-CodeCell")) == count, "HTML code cell count mismatch")
    exported = [
        i["src"].split(",", 1)[1].strip() for i in html.select('img[src^="data:image/png;base64,"]')
    ]
    require(images == exported, "HTML images differ from notebook")
    require(len(html.select("nav a")) == 12, "Expected links to all twelve sections")
    for anchor in html.select('a[href^="#"]'):
        require(html.find(id=anchor["href"][1:]) is not None, f"Broken link {anchor['href']}")
    require(not html.select("script[src], link[rel=stylesheet]"), "HTML uses external dependencies")
    for img in html.select("img"):
        require(img.get("alt") and "No description" not in img["alt"], "Figure lacks a description")
    require(len(html.select("details")) == count, "Missing expandable Python cells")
    print(
        f"12 sections, {count} executed code cells, {len(images)} figures, {len(locations)} unique syllabus IDs"
    )
    print("Evidence checks passed.", dict(statuses))


if __name__ == "__main__":
    main()
