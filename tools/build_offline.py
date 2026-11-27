#!/usr/bin/env python3
"""보일의 법칙 앱의 오프라인(다운로드) 버전을 만듭니다.

- Chart.js 를 파일 안에 넣어 인터넷 없이 그래프가 그려지게 합니다.
- Google 글꼴 대신 컴퓨터에 있는 글꼴(맑은 고딕 등)을 씁니다.
- 스프레드시트 연결을 끄고, 기록을 그 컴퓨터(브라우저)에만 저장합니다.

사용법: python3 tools/build_offline.py
결과:   boyles-law/보일의법칙_오프라인.html
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
src = (ROOT / "boyles-law" / "index.html").read_text(encoding="utf-8")
chart = (ROOT / "vendor" / "chart-4.4.1.umd.js").read_text(encoding="utf-8")


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise SystemExit(f"찾을 수 없거나 여러 번 나옵니다: {old[:60]}")
    return text.replace(old, new)


out = src
out = replace_once(out, '<script src="https://cdnjs.cloudflare.com/ajax/libs/Chart.js/4.4.1/chart.umd.min.js"></script>',
                   "<script>\n" + chart.replace("</script", "<\\/script") + "\n</script>")
out = replace_once(out, '<link rel="preconnect" href="https://fonts.googleapis.com">\n', "")
out = replace_once(out, '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap" rel="stylesheet">\n', "")
out = replace_once(out, "const OFFLINE = false;", "const OFFLINE = true;")
out = replace_once(out, "const LS_KEY = 'boyle-runs-v1';", "const LS_KEY = 'boyle-runs-offline-v1';")
out = replace_once(out, "<title>보일의 법칙 실험</title>", "<title>보일의 법칙 실험 (오프라인)</title>")

dest = ROOT / "boyles-law" / "보일의법칙_오프라인.html"
dest.write_text(out, encoding="utf-8")
print(f"만들었습니다: {dest.relative_to(ROOT)} ({dest.stat().st_size // 1024} KB)")
