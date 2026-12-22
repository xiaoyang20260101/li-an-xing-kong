# 《漓暗星空》官方網站（開發階段）

《漓暗星空》是開發中的開放大世界遊戲：與雙刀刺客漓曦、雪狐星伴雪夜一起，在星星熄滅的夜晚重新點亮整片天空。

這個 repo 是官方網站的公開門面，採用完全免費的架設方式：

- **官網**：Cloudflare Pages 免費版（`*.pages.dev` 網址），只放網頁、圖片與封面小動畫；單檔小於 25 MiB。
- **PC 下載**：GitHub Releases。單檔小於 2 GiB；超過就用 `tools/` 裡的工具切成 1.9 GiB 分段，並以 SHA-256 校驗後合併。
- **更新**：PC 版拆成 package，只下載有變更的包；官網改好後推上 GitHub，Cloudflare Pages 自動部署。

## 目錄

- `index.html`：官網首頁（全螢幕主視覺、公告、世界、角色、下載、開發進度、FAQ）
- `assets/`：樣式、腳本、封面影片與角色圖
- `downloads/latest.json`：PC 版版本與下載清單（由工具產生）
- `tools/`：分段、校驗、更新與 GitHub 連結設定工具
- `GITHUB_STEP1.md` / `GITHUB_STEP2.md` / `CLOUDFLARE_STEP3.md`：一步一步上線教學
- `CHECKLIST_FREE_SETUP.md`：免費上線檢查清單
- `UPDATE_GUIDE.md`：每次更新版本的做法

## 上線步驟（摘要）

1. 註冊 GitHub，建立公開 repo `li-an-xing-kong`，把本資料夾內容推上去（`index.html` 要在 repo 最外層）。
2. 套用 GitHub 名稱：`python tools/configure_github.py --username <你的GitHub名稱> --repo li-an-xing-kong`
3. 在 Cloudflare Pages 連接此 repo：Project name `darkstarrysky`（網址 `https://darkstarrysky.pages.dev`）、Production branch `main`、Build command `exit 0`、Build output directory `/`。
4. 第一個 PC 版 Release 上傳後，把 `assets/app.js` 的 `downloadReady` 改為 `true`，下載按鈕才會正式開啟。

## 之後升級

有收入或願意綁卡後，再買網域並把下載切到 Cloudflare R2（`download.你的網域`）。官網程式不用重做，只改 `assets/app.js` 與 `downloads/latest.json`。itch.io 可作測試版與曝光的備用頁。

## 安全提醒

公開 repo 不要放密碼、金鑰、未公開原始碼或未公開美術原檔；只放官網與公開下載檔。正式版安裝器建議做程式碼簽章，減少 Windows 不明發行者警告。
