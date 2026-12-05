# SAKKI-KOKO（高校受験編）

**高校受験の社会（地理・歴史・公民）** に特化した記憶アプリ。キャラクター「サッ記マン」の高校受験編。中学受験編の [SAKKI-MAN](https://github.com/HNHN-g1t/SAKKI-MAN) を土台に作り直した。

## アプリ（スマホで開く）

- [サッ記マン 日本地図タップドリル 高校受験編](https://sakki-koko.vercel.app/japan-map-quiz/) … 地図で覚える地理・歴史（[仕様](apps/japan-map-quiz/HANDOFF.md)。中学受験編からの引きつぎ）

## ドキュメント

| ファイル | 中身 |
|---|---|
| [docs/character.md](docs/character.md) | キャラクター「サッ記マン」の設定（中学受験編と共通） |
| [apps/japan-map-quiz/HANDOFF.md](apps/japan-map-quiz/HANDOFF.md) | 日本地図タップドリルの仕様・はまりどころ（中学受験編のもの） |

## 前提

- 対象：中1〜中3の高校受験生（と保護者）
- 範囲：地理・歴史・公民（時事問題はいったん外した）
- 方針：中学受験編の仕組み・配色をそのまま使い、中身を高校入試のレベルに合わせていく

## 最近の変更

- 2026-12-05 Claude：時事問題ではなく地理・歴史・公民の高校受験編にするため、SAKKI-MAN（中学受験編）を土台にリポジトリを作り直した。日本地図タップドリル・タイトル画面・ビルド・確認テスト（check.yml）を移し、表記を「高校受験」に。時事ニュースクイズ（apps/quiz）は外した（前の版は git の履歴に残っている）。iOS アプリ・App Store 用ページ・動画案は持ってきていない
- 2026-12-05 Claude：名前から jiji を外した（リポジトリ sakki-koko、URL https://sakki-koko.vercel.app/quiz/、フォルダ apps/quiz、記録 sakki-koko-v1）
- 2026-12-05 Claude：高校受験向けに問題を見直し。公民の基本とニュースをつなぐ問題を13問追加。全90問
- 2026-12-05 Claude：Vercel と連携
- 2026-12-04 Claude：リポジトリ作成。中学受験編（SAKKI-JIJI）の形式を引きつぎ、時事ニュースクイズを高校受験編として用意
