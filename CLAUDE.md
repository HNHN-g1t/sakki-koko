# SAKKI-KOKO 作業メモ（Claude 向け）

社会の暗記ヒーロー「サッ記マン」の **高校受験編（地理・歴史・公民）**。中学受験編 [SAKKI-MAN](https://github.com/HNHN-g1t/SAKKI-MAN) を土台に作り直した（2026-12-05）。キャラ設定は [docs/character.md](docs/character.md)。

- 対象は中学生（高校入試の社会）。用語は中学の教科書レベルで書く
- 時事問題はいったん外した（前の時事ニュースクイズは git の履歴にある）
- 仕組み（ビルド・テンプレート・確認テスト）を SAKKI-MAN で直したら、こちらにも同じ修正を入れる。こちらで直したものも SAKKI-MAN に返すか考える

## 公開URL（スマホで確認する場所）

メインは Vercel（ユーザーがスマホで見るのはこちら）:

- 入口: https://sakki-koko.vercel.app/
- ドリルをえらぶ画面: https://sakki-koko.vercel.app/menu/
- 日本地図タップドリル: https://sakki-koko.vercel.app/japan-map-quiz/
- 世界地図タップドリル: https://sakki-koko.vercel.app/world-map-quiz/
- 公民図解ドリル: https://sakki-koko.vercel.app/civics-quiz/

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
- 年代ならべかえ（歴史コース）：できごとと年は template.html の `ORDER_ERAS`。問題は年の順のできごとを4つずつ（2つずらして）区切って作る。同じステージに同じ年のできごとを入れない
- 確認テスト: `node apps/japan-map-quiz/tools/check.js`（全問題を正解・不正解で答える・4択の選択肢・禁則・やり直し。320/375px）。push すると GitHub Actions（`.github/workflows/check.yml`）でも走る
- 合戦ドリル（歴史コース）は template.html の BATTLE_STAGES・BATTLES。問題に `battle`（緯度・経度）があると、問題の前に `clashIntro`（日本刀2本が交差して火花。約1.2秒、そのあいだ問題文は隠しタップも受けない）、答えたあとに `showBattle`（オレンジ #FF5500→#FF8C1A→透明の放射グラデーションをぼかした不定形のエリア＋交差した日本刀のアイコン。画面の上で同じ大きさ）。日本刀は `KATANA`（反りのある刀身をベジェ曲線で描くグレーのシルエット）。印を問題中に出さないのは答えが見えてしまうため
- 正解の顔（サッ記マン）は、どの問題でも問題文の最後（？の右）に出す（右下だと解説にかぶる）。問題文が2行以上のときは、`placeQFace` で問題のウインドウの右上に置き、頭をウインドウの上へ出す（3つのドリル共通）
- 目のボタンは地図の右上（右下は手がふれやすいため。2026-12-07）、かくだいの案内はそのすぐ下。`fitTarget` は上を少しあけて合わせる。世界地図ドリルも同じ（公民図解ドリルだけは左上）
- 検証: ビルド → 確認テスト → ブラウザで 375px 幅で開き、はみ出し・コンソールエラーなしを見る

## 世界地図タップドリル（apps/world-map-quiz）・公民図解ドリル（apps/civics-quiz）

日本地図ドリルの template.html を写して、データと地図の部分を入れかえたもの。作り方の決まり・ビルド・確認テストは日本地図ドリルと同じ（`python3 apps/<名前>/tools/build.py`、`node apps/<名前>/tools/check.js`）。BGM は日本地図ドリルの `bgm/` を `../japan-map-quiz/bgm/` で使う。記録は `wmq-v1`・`ckq-v1`。

- 世界地図の形 `data/paths.json` は `tools/build_world.py` で作る（npm の world-atlas@2 の countries-50m.json と world-countries@5 の countries.json を引数にわたす）。地図は Natural Earth 1:50m（パブリックドメイン）、国の日本語名と州は world-countries（ODbL）。ミラー図法・中心 150°E
- 地図のつなぎ目（西経30度）は、template.html の `.seam`（海の色へのぼかしの帯）で切り口の縦の線を隠す。拡大してつなぎ目の近くを見ているときだけ、左右のはしにワープの三角（`#warpE`・`#warpW`）が出る
- 国名は `paths.json` の `l`（国の中でふちからいちばん遠い点）に置く。`lr` はその点から左右上下のふちまでの長さで、国名が収まらないときは template.html の `LEADER` の向きに国名を出して引き出し線を引く（表にない国は上）。名前を置く点が画面の外にある国は、名前を出さない（`.oob`）。国を足したら、各州の画面で国名が重ならないか見る
- 地形コースの形 `data/terrain.json` は `tools/build_terrain.py` で作る（Natural Earth 1:50m の ne_50m_geography_regions_polys と ne_50m_rivers_lake_centerlines の geojson を引数にわたす。github.com/nvkelso/natural-earth-vector の geojson/）。山脈・砂漠・草原＝ピンクの面（ふちをぼかす）、川＝青い線（中学受験編と同じ）。地形を足したら build_terrain.py の AREAS・RIVERS にも足す
- 世界地図の「テーマで国タップ」コースは template.html の THEME_STAGES・THEME_TAP（問題文は themeBreak で改行の位置を決める）。日本地図の歴史の場所コースの「開港地・戦場」ステージは HIST_TAP（このステージだけ問題ごとに kind "tap"）
- 世界地図の問題（国・首都・地形・歴史の場所）は template.html の QC_RAW・CONTINENTS・TERRAIN・HISTORY。首都・歴史の印は、その国の形の内側にあるかを確認テストで見る（海に落ちたものは陸へ少し寄せて、理由をコメントに書く）
- 公民の図 `data/paths.json` は `tools/build_figs.py` で作る（6つの図。機関＝node、矢印＝arrow。矢印の名前は矢印の向きにそって置く）。問題は template.html の CQ_RAW と ARROW_NOTES。機関・矢印の名前はいつも出す（ユーザーの希望。PC の横長の画面でも）。「光る矢印のはたらきは？」の問題だけ、答えるまで矢印の名前を隠す（`.ask-arrow`）。目のボタンはどの問題でも出し、押している間は箱の中に `NODE_HINTS` のはたらき（10字まで）を出す。目のボタンは図の左上、かくだいの案内はその下（図は上をあけて合わせる）。問題の光る矢印は `arrowShine` で白いキラッを横切らせる。正解の顔はいつも問題文の最後（？の右）

## タイトル画面（site/index.html）

絵 `site/title-1f.webp`（高校受験編の絵 941×1672 の上下に地の色 #EDE9E8 の余白を184pxずつ足した 941×2040。元の絵は git の履歴 2f0f70f にある）＋「はじめる」でドリルをえらぶ画面（`site/menu/index.html`）へ。絵を差し替えたら、`site/index.html` の縦横比・地の色・ボタンの位置（絵の下のあいている帯）を合わせ、`?v=` の数字も上げる。

## ファビコン

元画像は `site/favicon-source.webp`。差し替えたら `py -3 tools/build_icons.py`（Pillow が必要）で `site/` に各サイズを作り直す。アプリのページからは `../favicon.ico` などで参照する。
スマホはアイコンを強く覚え込むので、画像を差し替えたら `site/index.html`・`src/template.html`・`site/manifest.webmanifest` の `?v=` の数字を上げる。

## アプリを増やすとき

`apps/<名前>/`（`tools/build.py` をもつ）に置き、`tools/build_site.py` の `APPS` に1行、`site/menu/index.html` にボタンを1つ、`.github/workflows/check.yml` に確認テストを1行足す。
