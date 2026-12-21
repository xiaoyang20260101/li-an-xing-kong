# 第 3 步：連 Cloudflare Pages，官網正式上線

目標：把 GitHub repo 連到 Cloudflare Pages，拿到免費正式網址 `https://darkstarrysky.pages.dev`（你在 GitHub 註冊時 website 已先填這個網址，所以專案名稱要用 `darkstarrysky` 才對得上；若被占用會改名，小夜會同步修正 sitemap 與 GitHub 個人頁的 website）。

## 先複習目前進度

- 第 1 步：GitHub 帳號完成。
- 第 2 步：公開 repo `li-an-xing-kong` 建好，`index.html` 在最外層。
- 這一步只做：註冊 Cloudflare、連 repo、按部署。不用買網域、不用綁卡。

## 第 3 步 A：註冊 Cloudflare（約 3 分鐘）

1. 打開 https://dash.cloudflare.com/sign-up
2. 用你的 Gmail 註冊，密碼自己設定並保存好；不要把密碼或驗證碼傳給任何人，包括小夜。
3. 完成 Email 驗證，進入 Cloudflare 主控台。

檢查點 A：能看到主控台左側選單，就回報「Cloudflare 好了」。

## 第 3 步 B：建立 Pages 專案並連 GitHub（約 5 分鐘）

1. 左側選 **Workers & Pages**。
2. 按 **Create application**；頁面下方若有 Pages 區塊，選 **Get started** 或 **Continue to Pages**。
3. 選 **Import an existing Git repository**，再選 **GitHub**。
4. 第一次會跳 GitHub 授權：選 **Only select repositories**，只勾 `li-an-xing-kong`，按 **Install & Authorize**。
   - 只授權這一個 repo 就好，不用給 Cloudflare 你其他 repo 的權限。
5. 回到 Cloudflare，選 `li-an-xing-kong`，按 **Begin setup**。

檢查點 B：看到「Set up builds and deployments」設定畫面，先截圖給小夜確認再填下一段也可以。

## 第 3 步 C：填部署設定（照抄即可）

| 欄位 | 填什麼 |
| --- | --- |
| Project name | `darkstarrysky` |
| Production branch | `main` |
| Framework preset | `None`（若有此欄位） |
| Build command | `exit 0` |
| Build output directory | `/` |

說明：我們的官網是純 HTML/CSS/JS，不需要編譯；`exit 0` 是 Cloudflare 官方給純靜態站的做法。輸出目錄填 `/` 是因為 `index.html` 在 repo 最外層。若畫面不接受 `/`，先截圖給小夜，不要亂填 `dist` 之類的資料夾名。

按 **Save and Deploy**，等 1–2 分鐘。

檢查點 C：部署完成後會出現 `https://darkstarrysky.pages.dev` 網址。把網址傳給小夜；若專案名稱被占用、系統給了別的名字，也把實際網址傳來，小夜會同步修正 sitemap、文件與 GitHub 個人頁的 website。

## 第 3 步 D：上線檢查（約 3 分鐘）

1. 用電腦瀏覽器打開你的 `*.pages.dev` 網址：首屏封面、角色切換、下載區都要能看。
2. 用手機再開一次：底部快捷列、角色圖與按鈕不要擠在一起。
3. 點 Windows PC 下載按鈕：目前應顯示「開發中 · 敬請期待」並帶到開發進度，不會出現 404 錯誤頁。這是正常的，等第一個 PC 版 Release 上傳後小夜會開啟正式下載。
4. 截圖電腦版與手機版各一張傳給小夜。

## 常見卡點

- **repo 沒出現在清單**：多半是 GitHub 授權時沒勾到這個 repo。到 GitHub 的 Settings → Applications（或 Installations）找到 Cloudflare Workers & Pages，按 Configure 把 `li-an-xing-kong` 加進去，再回 Cloudflare 重整。
- **部署成功但打開是 404**：通常是輸出目錄填錯，或 `index.html` 不在最外層。先截圖部署設定與 repo 檔案清單給小夜，不要刪專案重來。
- **專案名稱被占用**：改用 `li-an-xing-kong` 或 `lianxingkong-site`，網址會跟著變；把新網址告訴小夜，小夜會同步修正 sitemap 與 GitHub 個人頁的 website，其他設定不變。
- **之後怎麼更新官網**：只要把改好的檔案推回 GitHub 的 `main` 分支，Cloudflare 會自動重新部署，不用再按一次設定。

## 完成後小夜接手的事

- 把實際網址寫入 sitemap 與專案文件，並同步雲端。
- 檢查下載連結與 `latest.json` 是否指向你的 GitHub Releases。
- 官網上線後，下一個里程碑回到遊戲本體：第 0 課 Blender，或先把官網網址分享給冉冉看。
