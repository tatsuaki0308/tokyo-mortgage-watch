# 東京住宅ローン比較・公式情報監視

東京都内の住宅ローンについて、主な銀行と地域金融機関の比較資料（2026年11月版・過去の参考資料）を表示し、各行公式サイトの更新を毎週確認するダッシュボードです。

- 公式サイトの変更を監視：毎週月曜9:17（日本時間）、GitHub Actions
- 内容変更の候補を記録。ただし商品条件・金利を自動で確定値として更新しません
- 掲載する古い参考金利は顧客にそのまま提示できません。必ず金融機関の最新条件と個別見積で確認してください
- GitHub Pagesでの公開後、 https://tatsuaki0308.github.io/tokyo-mortgage-watch/ から閲覧できます

## 初期設定

GitHub → **Settings → Pages → Build and deployment → Source を GitHub Actions に設定**。Actionsタブの「Weekly mortgage official-source check」で手動実行できます。以後、毎週月曜に巡回します。初回のActions実行でダッシュボードのソースがリポジトリに展開されます。

**注意：** GitHub Pages は公開サイトです。顧客名・社内秘資料・未公開情報は置かないでください。
