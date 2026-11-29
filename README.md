# Kaichan Studio サポートサイト

Kaichan Studio のアプリ共通のサポートサイトです。GitHub Pages で公開しています。

- 公開 URL: https://kaichan1224.github.io/support/
- 問い合わせ先（全アプリ共通）: kaichanstudio12@gmail.com

## 構成

| パス | 内容 |
|---|---|
| `index.html` | スタジオのトップ（アプリ一覧と問い合わせ先） |
| `assets/` | 共通スタイル、ロゴ、favicon |
| `<slug>/index.html` | アプリのサポート（よくある質問と問い合わせ先） |
| `<slug>/privacy.html` | プライバシーポリシー |
| `<slug>/terms.html` | 利用規約 |
| `_template/` | 新しいアプリ用のひな形（`_` で始まるので公開されない） |

`<slug>` は Bundle ID の最後の部分です（`com.kaichanStudio.dopagakiTennis` → `dopagakiTennis`）。
Unity の App Release Kit は、共通設定のサイト URL とこの名前から、次の 3 つの URL を自動で作ります。

- サポート URL: `https://kaichan1224.github.io/support/<slug>/`
- プライバシーポリシー URL: `…/<slug>/privacy.html`
- 利用規約 URL: `…/<slug>/terms.html`

## アプリを追加する

```bash
python3 scripts/new_app.py shizukaCamera "しずかカメラ" --icon path/to/icon.png
```

1. 作られたフォルダの各ページで「（要編集）」の箇所を書き換える。特にプライバシーポリシーは、広告や解析ツールを使う場合に必ず直す
2. トップの `index.html` のアプリ一覧に 1 行追加する
3. コミットして push すると、数分で公開される
