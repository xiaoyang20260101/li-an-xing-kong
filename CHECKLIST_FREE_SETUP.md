# 《漓暗星空》免費上線檢查清單

結論：不難，第一次設定約 30–45 分鐘。難的不是寫程式，而是註冊帳號與按授權；檔案、連結和分段工具都已準備好。

## 你要做的事

- [ ] 註冊 GitHub 帳號（約 5 分鐘）
- [ ] 建立公開 repo：`li-an-xing-kong`（約 2 分鐘）
- [ ] 註冊 Cloudflare 帳號（約 5 分鐘）
- [ ] 在 Cloudflare Pages 連接 GitHub repo 並按部署（約 5 分鐘）
- [ ] 把 GitHub 帳號名稱告訴小夜（約 1 分鐘）

## 小夜幫你做的事

- [ ] 官網檔案已準備：首頁、封面小動畫、下載區、FAQ
- [ ] 下載連結改成你的 GitHub Releases（收到 Username 後執行 `tools/configure_github.py`）
- [ ] 第 2、3 步教學已準備：`GITHUB_STEP2.md`、`CLOUDFLARE_STEP3.md`
- [ ] 上線後把實際 `*.pages.dev` 網址寫入 `sitemap.xml`
- [ ] 第一個 PC 版 Release 上傳後，把 `assets/app.js` 的 `downloadReady` 改為 `true`（此前下載按鈕顯示「開發中 · 敬請期待」，不會連到 404）
- [ ] PC 客戶端分段工具已準備：切成 1.9 GiB 以下分段
- [ ] SHA-256 校驗與 `latest.json` 版本清單已準備
- [ ] 上線後測試下載、合併與校驗

## 每次更新版本時

1. 把新版 PC 客戶端打包成 zip 或安裝器。
2. 執行 `tools/make_release.py`，產生分段檔與 `latest.json`。
3. 到 GitHub Releases 建立新版本，上傳分段檔。
4. 官網下載按鈕會連到最新版；玩家用啟動器續傳、校驗、合併。

預估每次更新約 10 分鐘，主要是上傳大檔的時間。

## 常見卡點

- GitHub repo 必須公開，玩家才能不用登入下載 Release。
- 公開 repo 不要放密碼、金鑰、未公開原始碼；只放官網與下載檔。
- 單一 Release 檔案要小於 2 GiB；工具預設切 1.9 GiB。
- 官網單檔要小於 25 MiB；封面影片已壓到約 5 MB。
- 免費網址會是 `*.pages.dev`；之後有預算再換自己的網域，官網不用重做。
