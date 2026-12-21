# GitHub 第 2 步：建立公開 repo 並上傳官網 v3

目標：把官網 v3 放到 GitHub 公開 repo `li-an-xing-kong`，下一步才能連 Cloudflare Pages 讓官網上線。

## 先複習目前進度

- 第 1 步已完成：你有 GitHub 帳號，並把 Username 告訴小夜。
- 小夜已用你的 Username 套用下載連結（`tools/configure_github.py`），官網包已是正式版連結。
- 這一步只做兩件事：建 repo、上傳檔案。不用寫程式。

## 第 2 步 A：建立 repo（約 2 分鐘）

1. 登入 GitHub 後，打開建立 repo 的頁面：https://github.com/new
2. Repository name 填：`li-an-xing-kong`
3. Description 可填：`《漓暗星空》官方網站`
4. 選 **Public**（公開）。玩家之後要不用登入就能下載 PC 版，所以必須公開。
5. 「Initialize this repository with」下面的 README、.gitignore、license **都不要勾**。我們自己的檔案裡已經有 README，勾了反而會衝突。
6. 按 **Create repository**。

檢查點 A：畫面會跳到一個空 repo，上面有你的名稱與 `li-an-xing-kong`。把這個畫面截圖傳給小夜，或只回報「repo 建好了」。

## 第 2 步 B：上傳官網檔案（約 5 分鐘）

1. 在空 repo 頁面，點 **uploading an existing file**（或 Add file → Upload files）。
2. 先把小夜給的 v3 zip 解壓縮，打開資料夾 `li-an-xing-kong-free-site-v3`。
3. 把資料夾**裡面**的所有檔案與子資料夾一起拖進上傳區（`index.html`、`assets`、`downloads`、`tools` 等）。
   - 重點：拖「內容」，不要拖最外層資料夾本身。`index.html` 必須在 repo 最外層，官網才會正確顯示。
   - 不要上傳遊戲安裝檔、zip 大檔或任何密碼金鑰；PC 大檔之後走 Releases，不放 repo。
4. 下方 Commit changes 的標題可寫：`官網 v3 門面版上線`
5. 按 **Commit changes**，等上傳完成。

檢查點 B：repo 首頁的檔案清單最外層看得到 `index.html`、`assets`、`downloads`、`README.md`。截圖傳給小夜確認；若 `index.html` 被包在另一層資料夾裡，先不要進行下一步，小夜會教你移出來。

## 常見卡點

- **名稱已被占用（repo 名稱）**：repo 名稱只需要在你的帳號下不重複，`li-an-xing-kong` 幾乎不會撞名；若跳紅字，截圖給小夜。
- **上傳區拖不進去**：改用上傳區的「choose your files」選檔案；子資料夾 `assets/characters` 要一起選到。一次沒選齊也沒關係，可以再 Add file → Upload files 補傳。
- **傳錯層級**：若 repo 裡多了一層 `li-an-xing-kong-free-site-v3` 資料夾，官網會 404。先停下截圖，小夜會帶你修正，不用刪 repo 重來。
- **想之後更新更方便**：之後每次改官網，都可以用 Add file → Upload files 覆蓋同名檔案；等你和夥伴習慣後，小夜再教你用 GitHub Desktop，一鍵同步會更快。

## 完成後

回報「repo 好了」給小夜，下一步就是第 3 步：註冊 Cloudflare 並把 repo 連上 Pages，官網就會有正式網址。
