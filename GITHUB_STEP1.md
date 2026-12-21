# GitHub 註冊第 1 步：先完成帳號

目標：註冊免費 GitHub 帳號，之後用來放《漓暗星空》官網檔案與 PC 下載 Release。

## 先複習目前進度

- 官網 v3 已採用：全螢幕主視覺、平台下載按鈕、進入官網、側邊活動入口、角色切換。
- 官網之後放 Cloudflare Pages 免費版；PC 大檔放 GitHub Releases。
- 現在只差 GitHub 帳號與公開 repo。完成帳號後，小夜會幫你把 v3 裡的下載連結換成你的 GitHub 名稱。

## 第 1 步只做這一件事

1. 打開 GitHub 註冊頁：https://github.com/signup
2. Email 用你平常收信的 Gmail。
3. Username 先試這三個，依序選第一個能用的：
   - `lianxingkong-studio`
   - `yeli-studio`
   - `lian-xing-kong`

   小夜在 2026-12-21 21:55 先幫你查過：上面三個都沒有公開的 GitHub 頁面，第一個很有機會能用（最終仍以註冊畫面的檢查為準）。若三個都被擋下，再依序試備用名：`li-an-xing-kong-studio`、`yeli-lianxingkong`。不要試 `lianxingkong`，那個已經有人用了。
4. Password 自己設定並保存好；不要把密碼、驗證碼傳給任何人，包括小夜。
5. 完成 GitHub 的驗證與 Email 驗證碼。
6. 若畫面出現 `website`、`Place`、`Occupation`、`Interests` 這類個人資料欄位，這樣填：
   - `website`：先填 `https://darkstarrysky.pages.dev`。不要只填 `https://darkstarrysky`，因為網址需要有 `.pages.dev` 這類結尾才算完整；官網正式部署後若專案名不同，再回來改。
   - `Place`：填 `Taiwan`（比 `Asia` 更準確）。
   - `Occupation`：填 `Indie game developer`。若是下拉選單，選最接近的 `Developer`、`Student` 或 `Other`。
   - `Interests`：填 `Game development, Unity, Blender, anime games`。若是勾選，選程式、遊戲開發、美術/設計相關項目。
7. 進入 GitHub 首頁後，把你最後用的 Username 告訴小夜，或傳一張已登入畫面的截圖（不要截到密碼或驗證碼）。

## 檢查點

你回報 Username 後，下一步才是建立公開 repo：`li-an-xing-kong`。repo 只放官網與 Release，不要放密碼、金鑰或未公開原始碼。

## 小夜接手做的事

收到 Username 後，小夜會執行：

```bash
python tools/configure_github.py --username 你的GitHub名稱 --repo li-an-xing-kong
```

這會把 `assets/app.js` 與 `downloads/latest.json` 裡的 `YOUR_GITHUB_NAME/YOUR_REPO` 換成正式連結，然後再帶你建 repo 與連 Cloudflare Pages。
