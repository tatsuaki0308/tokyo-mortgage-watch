# 東京住宅ローン比較・公式情報監視

東京の主要住宅ローン24金融機関の公式ページを毎週巡回し、**関連するテキストの変更候補**と取得失敗を公開するシステムです。

## 稼働状況と制約
- 監視先: `data/sources.json` (24件、地域銀行含む)
- 自動チェック: GitHub Actionsの毎週月曜09:17（日本時間）と手動実行
- 表示: `index.html` の公開ページ。変更履歴・取得状況・公式リンク
- 変動金利・店頭金利・団信・借入条件の**数値の自動確定は未実装**。公式サイトの更新を検知して、担当者が元データを確認する運用です
- 以前作成した16ページのPDF・Wordや23比較表は公開リポジトリに含めていません。過去の金利を最新として表示しないためです

## 最後の設定
1. [Settings → Pages](https://github.com/tatsuaki0308/tokyo-mortgage-watch/settings/pages) を開く
2. **Build and deployment → Source** を **GitHub Actions** に変更する
3. [Actions → Weekly mortgage official-source check](https://github.com/tatsuaki0308/tokyo-mortgage-watch/actions/workflows/weekly.yml) を開き **Run workflow** を押す
4. 成功後、https://tatsuaki0308.github.io/tokyo-mortgage-watch/ に公開されます

注意: GitHub Actionsが無効な場合はActionsの有効化が必要です。GitHub Pagesの設定とActionsの有効化は、このチャットから変更できません。またGitHub Actionsのスケジュールは混雑等で遅れる場合があります。

## データ
- `data/sources.json`: 公式URLと銀行名
- `data/snapshots.json`: 前回巡回したページのダイジェスト
- `data/history.json`: 検知した変更候補
- `data/state.json`: 最終巡回結果・取得失敗
- `scripts/check.py`: HTML・PDFの住宅ローン関連テキスト差分を確認

## 顧客・社内稟議での使用

**監視結果をそのまま融資条件の確定値として提出しないでください。** 金利の適用年月、店頭金利・優遇幅・団信上乗せ、借入条件、東京の取扱エリア、商品名、LTV、手数料、融資実行日等を銀行公式資料と個別見積で照合してください。新商品・金利改定の兆候を拾う補助資料です。

一般公開サイトには顧客情報・社内秘資料を置かないでください。
