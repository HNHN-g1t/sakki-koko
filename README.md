# SAKKI-KOKO（高校受験編）

**高校受験の社会・時事問題** に特化した記憶アプリ。キャラクター「サッ記マン」の時事版・高校受験編（中学受験編：[SAKKI-JIJI](https://github.com/HNHN-g1t/sakki-jiji)、兄弟リポジトリ：[SAKKI-MAN](https://github.com/HNHN-g1t/SAKKI-MAN)）。

## アプリ（スマホで開く）

- [時事ニュースクイズ 高校受験編](https://sakki-koko.vercel.app/quiz/) … ニュースの4択 → 解説 → 「つながる知識」（[出典一覧](apps/quiz/SOURCES.md)）

## ドキュメント

| ファイル | 中身 |
|---|---|
| [docs/ideas.md](docs/ideas.md) | これから足したい機能・問題 |
| [apps/quiz/SOURCES.md](apps/quiz/SOURCES.md) | 問題の出典と確認日 |

## 前提

- 対象：中1〜中3の高校受験生（と保護者）
- 範囲：2027年入試に向けた時事（おおむね2025年夏〜2026年秋のニュース）と、そこからつながる地理・歴史・公民の知識
- 方針：ニュースで「おっ」と思わせて、教科書の知識で「定着」させる。中学受験編より公民（政治・経済・国際）を深める

## 最近の変更

- 2026-12-05 Claude：名前から jiji を外した（リポジトリ sakki-koko、URL https://sakki-koko.vercel.app/quiz/、フォルダ apps/quiz、記録 sakki-koko-v1）
- 2026-12-05 Claude：高校受験向けに問題を見直し。公民の基本とニュースをつなぐ問題を13問追加（議院内閣制・選挙制度・内閣不信任・衆議院の優越・憲法改正・金融政策・財政政策・円安・逆進性・社会保障・有限責任・拒否権・パリ協定）。アジア大会の期間・会場・マスコットなど入試に出にくい5問を外し、解説の「つながる知識」に中学公民の用語を追加。全90問
- 2026-12-05 Claude：Vercel と連携（https://sakki-jiji-koko.vercel.app/）
- 2026-12-04 Claude：リポジトリ作成。中学受験編（SAKKI-JIJI）の形式をそのまま引きつぎ（apps/・tools/build_site.py・site/・vercel.json・GitHub Pages）、時事ニュースクイズを高校受験編として用意。問題は中学受験編の82問（出典確認済み）を出発点としてコピー。記録は sakki-jiji-koko-v1 に分けた
