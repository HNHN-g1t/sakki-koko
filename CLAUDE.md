# SAKKI-KOKO 作業メモ（Claude 向け）

社会の暗記ヒーロー「サッ記マン」の **高校受験編（地理・歴史・公民）**。中学受験編 [SAKKI-MAN](https://github.com/HNHN-g1t/SAKKI-MAN) を土台に作り直した（2026-12-05）。キャラ設定は [docs/character.md](docs/character.md)。

- 対象は中学生（高校入試の社会）。用語は中学の教科書レベルで書く
- 時事問題はいったん外した（前の時事ニュースクイズは git の履歴にある）
- 仕組み（ビルド・テンプレート・確認テスト）を SAKKI-MAN で直したら、こちらにも同じ修正を入れる。こちらで直したものも SAKKI-MAN に返すか考える

## 公開URL（スマホで確認する場所）

メインは Vercel（ユーザーがスマホで見るのはこちら）:

- 入口: https://sakki-koko.vercel.app/
- 日本地図タップドリル: https://sakki-koko.vercel.app/japan-map-quiz/

予備に GitHub Pages（https://hnhn-g1t.github.io/sakki-koko/）。

main に push すると、Vercel（`vercel.json`）と GitHub Actions（`.github/workflows/pages.yml`）の両方が `tools/build_site.py` でビルドして公開する（1〜2分）。

**コミットの作者は必ず `HNHN <821yas@gmail.com>` にする**（`git config user.name HNHN` / `git config user.email 821yas@gmail.com`）。Vercel の無料プランは、Vercel アカウントにいない作者のコミットを公開しない（数秒で failure になる）。

## 作業ルール

- 質問されたら、まず質問に答える。制作・変更は、必要なら進めてよいか確認してから着手する。
- 確率・集計など数値が絡むものは、必ずコードを実行して結果を出す（暗算・推定で答えない）。
- 変更したら README.md「最近の変更」の先頭に `日付 Claude：内容` を1行足す。
- 検証が通ったら main に push まで済ませる（スマホで見られないと終わっていない）。
- デザインの好み・却下・こだわりは ME リポジトリ（https://github.com/HNHN-g1t/ME）の「サッ記マンのデザイン趣向.md」「アプリの基本設計思想.md」にある。画面やデザインの作業の前に読む。

## 日本地図タップドリル（apps/japan-map-quiz）

詳しい仕様・座標系・はまりどころは [apps/japan-map-quiz/HANDOFF.md](apps/japan-map-quiz/HANDOFF.md)（中学受験編のときに書いたもの）。

- `index.html` はビルドの出力。直接編集しない。`src/template.html` を直す
- ビルド（Windows は `py -3`、それ以外は `python3`）:

  ```
  py -3 apps/japan-map-quiz/tools/build.py
  ```

- ビルドした `index.html` も必ずコミットする。忘れると Actions の「ビルド忘れチェック」で公開が止まる
- 作り方の決まり：画面とプログラムは1つの HTML ファイル。BGM だけ別ファイル（`bgm/` の mp3 2曲）。JavaScript のライブラリは使わない（文字は Google Fonts）。記録は端末の中（localStorage の `jmq-v1`。中学受験編とはドメインがちがうので別の記録になる）。色は `:root` とダークの2か所の変数でだけ決め、文字と背景のくらべやすさは `tools/contrast.py` で確かめる
- 確認テスト: `node apps/japan-map-quiz/tools/check.js`（全問題を正解・不正解で答える・4択の選択肢・禁則・やり直し。320/375px）。push すると GitHub Actions（`.github/workflows/check.yml`）でも走る
- 検証: ビルド → 確認テスト → ブラウザで 375px 幅で開き、はみ出し・コンソールエラーなしを見る

## タイトル画面（site/index.html）

絵 `site/title-1f.webp`（高校受験編の絵 941×1672 の上下に地の色 #EDE9E8 の余白を184pxずつ足した 941×2040。元の絵は git の履歴 2f0f70f にある）＋「はじめる」で日本地図タップドリルへ。絵を差し替えたら、`site/index.html` の縦横比・地の色・ボタンの位置（絵の下のあいている帯）を合わせ、`?v=` の数字も上げる。

## ファビコン

元画像は `site/favicon-source.webp`。差し替えたら `py -3 tools/build_icons.py`（Pillow が必要）で `site/` に各サイズを作り直す。アプリのページからは `../favicon.ico` などで参照する。
スマホはアイコンを強く覚え込むので、画像を差し替えたら `site/index.html`・`src/template.html`・`site/manifest.webmanifest` の `?v=` の数字を上げる。

## アプリを増やすとき

`apps/<名前>/` に置き、`tools/build_site.py` の `APPS` に1行足す。入口ページは今はタイトル画面なので、アプリを増やすときは入口の作りを相談する。
