"""Update patch-list.json from the Google Sheet.

The app's 「목록 새로 받기」 downloads patch-list.json from this repository, so
everything that changes the list ends here. Run by .github/workflows/sync-patch-list.yml
(every 6 hours and from the Actions tab); only the Python standard library is used.

    python tools/sync_patch_list.py [--sheet <published CSV URL>] [--out patch-list.json] [--force]

* Sheet (the list itself, when given): columns 플랫폼 · 게임 · 버전 · 날짜 · 배포처 (link as
  plain text); other columns such as 메모 are ignored. Bad rows are skipped and listed in
  the log. If the sheet suddenly has far fewer rows than the current list (an accidental
  delete, the wrong tab), nothing is written unless --force.
* Without a sheet the current patch-list.json is the base.
* The developer's own release posts are rows of the sheet like any other (no blog crawling).
* The same post and game twice (`룬 마스터 2` / `룬마스터 2` — spaces and letter case
  aside) is kept once — the row with the later date, or the lower row on the same date;
  the log names the rows left out.

The file is rewritten only when the entries change (newest date first).
"""

import argparse
import csv
import datetime as dt
import io
import json
import re
import sys
import time
import urllib.request
from pathlib import Path
from urllib.parse import parse_qs, urlparse

HEADER = ["플랫폼", "게임", "버전", "날짜", "배포처"]
UA = {"User-Agent": "RetroHangul-list-sync (+https://github.com/Nickelback53/retro-translate-patch)"}



def fetch(url: str, tries: int = 3) -> str:
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                return r.read().decode("utf-8-sig", "replace")
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(3 * (i + 1))
    raise RuntimeError("unreachable")


def clean(v) -> str:
    return re.sub(r"\s+", " ", str(v if v is not None else "")).strip()


def iso_date(v: str) -> str:
    s = clean(v)
    m = re.match(r"^(\d{4})\s*[.\-/]\s*(\d{1,2})\s*[.\-/]\s*(\d{1,2})", s)
    return f"{int(m[1]):04d}-{int(m[2]):02d}-{int(m[3]):02d}" if m else ""


def author_from_url(url: str) -> str:
    u = urlparse(url)
    host = (u.hostname or "").lower()
    parts = [p for p in u.path.split("/") if p]
    if host == "github.com" and parts:
        return parts[0]
    if host.endswith(".github.io"):
        return host[: -len(".github.io")]
    if host.endswith(".tistory.com"):
        return host[: -len(".tistory.com")]
    if host in ("blog.naver.com", "m.blog.naver.com"):
        q = parse_qs(u.query)
        if "blogId" in q:
            return q["blogId"][0]
        if parts and not parts[0].endswith(".naver"):
            return parts[0]
    if host.endswith(".blogspot.com"):
        return host[: -len(".blogspot.com")]
    return ""


def post_key(url: str) -> str:
    """One key per release post: `https://x.tistory.com/m/12/` == `http://X.tistory.com/12`."""
    u = urlparse(url.strip())
    host = (u.hostname or "").lower()
    path = u.path
    if host.endswith(".tistory.com") and path.startswith("/m/"):
        path = path[2:]
    return host + path.rstrip("/") + (f"?{u.query}" if u.query else "")


def same_game(e: dict) -> tuple:
    """One post may release several games, so only the same post *and* the same game is a
    copy; spaces and letter case in the name do not make another game."""
    return (post_key(e["url"]), e["platform"].lower(), re.sub(r"\s+", "", e["title"]).lower())


def entry(platform: str, title: str, version: str, date: str, url: str) -> dict:
    url = url.strip()
    return {
        "platform": clean(platform),
        "title": clean(title),
        "version": clean(version),
        "author": author_from_url(url),
        "date": iso_date(date),
        "url": url,
    }


def read_sheet(text: str) -> tuple[list[dict], list[str]]:
    rows = list(csv.reader(io.StringIO(text)))
    if not rows:
        raise SystemExit("시트가 비어 있어요")
    head = [clean(h) for h in rows[0]]
    missing = [h for h in HEADER if h not in head]
    if missing:
        raise SystemExit(f"시트 첫 줄에 이 칸이 없어요: {missing} (지금 첫 줄: {head})")
    col = {h: head.index(h) for h in HEADER}
    out, bad = [], []
    for n, r in enumerate(rows[1:], 2):
        get = lambda h: r[col[h]] if col[h] < len(r) else ""  # noqa: E731
        if not any(clean(c) for c in r):
            continue
        e = entry(get("플랫폼"), get("게임"), get("버전"), get("날짜"), get("배포처"))
        problem = (
            "게임 이름이 비었어요" if not e["title"]
            else "배포처가 http(s):// 주소가 아니에요" if not re.match(r"^https?://[^\s/]+\.[^\s]+$", e["url"])
            else "날짜를 읽을 수 없어요" if clean(get("날짜")) and not e["date"]
            else ""
        )
        if problem:
            bad.append(f"{n}번째 줄: {problem} — {' | '.join(clean(c) for c in r[:5])}")
            continue
        out.append(e)
    return out, bad


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sheet", default="", help="the sheet's published CSV address (파일 → 공유 → 웹에 게시 → CSV)")
    ap.add_argument("--out", default=str(Path(__file__).resolve().parents[1] / "patch-list.json"))
    ap.add_argument("--force", action="store_true", help="write even if the sheet shrank a lot")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")

    out = Path(a.out)
    current = json.loads(out.read_text(encoding="utf-8")) if out.exists() else {"entries": []}
    old = current.get("entries", [])

    if a.sheet.strip():
        base, bad = read_sheet(fetch(a.sheet.strip()))
        for b in bad:
            print(f"::warning::{b}")
        print(f"시트: {len(base)}줄 (건너뜀 {len(bad)})")
        if len(old) >= 100 and len(base) < len(old) * 0.8 and not a.force:
            print(f"::error::시트 줄 수가 크게 줄었어요 ({len(old)} → {len(base)}). 실수가 아니면 Actions 에서 force 로 다시 실행해 주세요.")
            return 1
    else:
        base = old
        print(f"시트 주소가 없어요 — 지금 목록({len(old)}줄)을 그대로 다시 정리해요")

    entries = base
    # A row copied twice in the sheet: keep the newer one (later date; on the same date the
    # row further down, which was pasted later).
    seen: dict[tuple, int] = {}
    unique: list[dict] = []
    for e in entries:
        k = same_game(e)
        if k not in seen:
            seen[k] = len(unique)
            unique.append(e)
            continue
        prev = unique[seen[k]]
        keep, drop = (e, prev) if e["date"] >= prev["date"] else (prev, e)
        unique[seen[k]] = keep
        print(f"::notice::같은 글의 같은 게임이 두 줄이라 새 줄만 남겨요: "
              f"「{keep['title']}」 {keep['version'] or '-'} {keep['date'] or '-'} (뺀 줄: 「{drop['title']}」 "
              f"{drop['version'] or '-'} {drop['date'] or '-'}) — {e['platform']}, {e['url']}")
    unique.sort(key=lambda e: e["date"], reverse=True)

    if unique == old:
        print("바뀐 것 없음")
        return 0
    # Minutes, Korean time: the app keeps whichever list (bundled or downloaded) has the
    # later `updated`, so two lists of the same day must still compare apart.
    kst = dt.timezone(dt.timedelta(hours=9))
    data = {"schema": 1, "updated": dt.datetime.now(kst).strftime("%Y-%m-%d %H:%M"), "entries": unique}
    out.write_text(json.dumps(data, ensure_ascii=False, indent=0) + "\n", encoding="utf-8", newline="\n")
    print(f"patch-list.json: {len(old)} → {len(unique)}줄")
    return 0


if __name__ == "__main__":
    sys.exit(main())
