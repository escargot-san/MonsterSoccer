# monster_soccer_main
妖怪サッカーの紹介サイト（13言語）。Play Console に登録するプライバシーポリシーの URL もここ（privacy.html）。

- index.html（日本語）, en.html, zh-hans.html … トップ
- privacy.html（日本語）, privacy-en.html … プライバシーポリシー
- terms.html（日本語）, terms-en.html … 利用規約（13言語）
- faq.html（日本語）, faq-en.html … よくある質問（元は docs/FAQ.md と docs/faq/<言語>.md）
- changelog.html（日本語）, changelog-en.html … 変更履歴（元は docs/CHANGELOG.md と docs/changelog/<言語>.md。訳のない言語は英語のページへ）
- guide.html（日本語）, guide-en.html … 遊び方ガイド（元は docs/GUIDE.md と docs/guide/<言語>.md、画面の画像は assets/guide/<言語>/。訳のない言語は英語のページへ）
- commerce.html … 特定商取引法に基づく表記、fund.html … 資金決済法に基づく表示（どちらも日本語だけ）
- assets/style.css, assets/img/banner-ja.webp（バナー 1024×338）

## 文章の直し方
ページは直接書きかえず、元の文章を直して作り直します。
- プライバシーポリシー：monster_soccer/docs/PRIVACY_POLICY.md（日本語・正）と docs/privacy/<言語>.md（参考訳）
- 利用規約：monster_soccer/docs/TERMS_OF_SERVICE.md（日本語・正）と docs/terms/<言語>.md（参考訳）
- 特商法・資金決済法：monster_soccer/docs/COMMERCE.md、docs/FUND_SETTLEMENT.md（〔 〕の部分を埋めてから公開）
- トップ：tools/site_text.py
直したら monster_soccer フォルダで `python misc/monster_soccer_main/tools/build_privacy.py` を実行すると、
全言語のページと、アプリ内（app/src/main/assets/legal/）・サーバー（/legal/privacy, terms, commerce, fund）の文章がまとめて作り直されます。

## 遊び方ガイドの直し方
- docs/GUIDE.md と docs/guide/en.md を直します。`![説明](画像の名前)` と書くと assets/guide/<言語>/画像の名前.webp が出ます。続けて書くと横に並びます。
- 画像を差し替えるときは、同じ名前・同じ大きさ（640×1344 の webp）で上書きします。
- 言語を増やすときは、docs/guide/<言語>.md と assets/guide/<言語>/ の画像を足します。

## 変更履歴の書き足し方
1. 遊び方に関わる変更が main に入ったら、docs/CHANGELOG.md と docs/changelog/en.md の「次の更新」（`<!-- -->` の中）に1行足します。ここはサイトに出ません。
2. アプリの版を上げたら、`<!-- 次の更新…` と `次の更新の終わり -->` の行を消し、「## 0.20（2026年…月…日）」の見出しに変えます。その上に、空の「次の更新」を新しく作ります。
3. 最後の行の更新日を直して、build_privacy.py を実行します。

- 遊ぶ人に分かる言葉で書きます。PR の番号、エンジンの版、サーバーの中のことは書きません。
- 不正対策や守りのしくみ、悪用のしかたが分かる不具合は書きません。
- 弱くなった、出にくくなった、コストが上がったなど、遊ぶ人に不利な変更も書きます。
