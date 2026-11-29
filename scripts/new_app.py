#!/usr/bin/env python3
"""新しいアプリのサポートページ一式を _template から作る。

使い方:
  python3 scripts/new_app.py <slug> "<アプリ名>" [--icon path/to/icon.png] [--date 2026年12月1日]

<slug> は URL のフォルダ名。Bundle ID の最後の部分と同じにする
（例 com.kaichanStudio.dopagakiTennis → dopagakiTennis → https://kaichan1224.github.io/support/dopagakiTennis/）。
こうしておくと、Unity 側（App Release Kit）は siteSlug を空のままで URL が自動で決まる。
"""
import argparse, datetime, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
EMAIL = "kaichanstudio12@gmail.com"
STUDIO = "Kaichan Studio"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slug"); ap.add_argument("name")
    ap.add_argument("--icon"); ap.add_argument("--date")
    a = ap.parse_args()
    if not a.slug.replace("-", "").isalnum() or not a.slug.isascii():
        sys.exit("slug は英数字とハイフンだけにしてください（例 dopagakiTennis）")
    dest = ROOT / a.slug
    if dest.exists():
        sys.exit(f"{dest} はすでにあります")
    d = datetime.date.today()
    date = a.date or f"{d.year}年{d.month}月{d.day}日"
    dest.mkdir()
    for src in (ROOT / "_template").glob("*.html"):
        text = src.read_text(encoding="utf-8")
        for k, v in {"{{APP_NAME}}": a.name, "{{SLUG}}": a.slug, "{{EMAIL}}": EMAIL,
                     "{{STUDIO}}": STUDIO, "{{DATE}}": date, "{{YEAR}}": str(d.year)}.items():
            text = text.replace(k, v)
        (dest / src.name).write_text(text, encoding="utf-8")
    if a.icon:
        shutil.copy(a.icon, dest / "icon.png")
    else:
        shutil.copy(ROOT / "assets" / "apple-touch-icon.png", dest / "icon.png")
    print(f"作成しました: {dest}")
    print("次: 各ページの「要編集」の箇所を書き換え、トップの index.html のアプリ一覧に追加してください。")

if __name__ == "__main__":
    main()
