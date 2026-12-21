# 《漓暗星空》免費版官網與 PC 下載架設

這版完全不用買網域、不用綁卡：官網用免費子網域，PC 大檔用 GitHub Releases 分段下載。

## v3 門面更新（2026-12-21）

依冉冉同步包的方向，官網首頁已改成遊戲官網門面版：全螢幕封面小動畫、大標語、Windows PC / Google Play / App Store 下載按鈕、右上角「進入官網」、桌機右側活動入口與手機底部快捷列。圖片使用現有封面主視覺、載入畫面與六位角色立繪，不用示意圖。

WordPress 結論：不建議把 WordPress.com 免費版當主官網；免費版有 1 GB 儲存、wordpress.com 子網域、訪客會看到 WordPress.com 廣告、不能用自訂網域、不能安裝外掛。自架 WordPress 之後可當公告/新聞後台，但需要網域與主機（PHP 8.3+、MariaDB 10.11+ 或 MySQL 8.4+、HTTPS）並持續更新、備份與資安維護；目前免費門面仍用 Cloudflare Pages，PC 大檔仍用 GitHub Releases。

## 免費架構

- 官網：Cloudflare Pages 免費版，先用 `你的專案.pages.dev` 網址。官網只放網頁、圖片與封面小動畫；單檔需小於 25 MiB。
- PC 下載：GitHub Releases。單一檔案需小於 2 GiB，但總容量與下載頻寬不限；超過 2 GiB 就用本包工具切成 1.9 GiB 分段。
- 備用頁：itch.io 免費專案頁，可放測試版與曝光；單檔大小有限制，可申請提高，butler 可處理較大版本與差分更新。
- 不先用 R2：R2 免費額度很好，但啟用需要付款方式；等之後願意綁卡或正式營運，再切換到 R2 主下載。

## 一步一步上線

1. 註冊 GitHub，建立公開 repo，例如 `li-an-xing-kong`。公開 repo 只放官網與 Release，不要放未公開原始碼或金鑰。
2. 把本資料夾推到 GitHub repo。
3. 註冊 Cloudflare，建立 Pages 專案，連接 GitHub repo，部署後會得到 `*.pages.dev` 網址。
4. 套用 GitHub 名稱：執行 `python tools/configure_github.py --username 你的GitHub名稱 --repo li-an-xing-kong`，它會把 `assets/app.js` 與 `downloads/latest.json` 裡的 `xiaoyang20260101/li-an-xing-kong` 換成正式連結。
5. 打包 PC 客戶端成 zip 或安裝器，例如 `LiAnXingKong-0.1.0.zip`。
6. 執行分段工具：

```bash
python tools/make_release.py --input LiAnXingKong-0.1.0.zip --version 0.1.0 --repo xiaoyang20260101/li-an-xing-kong --out release-out
```

7. 到 GitHub repo 的 Releases 建立 `v0.1.0`，上傳 `release-out` 裡的分段檔、`latest.json`、`SHA256SUMS.txt`。
8. 把 `release-out/latest.json` 複製回 `downloads/latest.json` 並推上 GitHub，官網下載按鈕會連到最新 Release。
9. 用 `tools/download_and_join.py` 測試下載、校驗與合併；正式版再把同樣邏輯做進啟動器。

## 玩家下載方式

- 客戶端小於 2 GiB：直接下載單一安裝器或 zip。
- 客戶端大於 2 GiB：下載 `.part001`、`.part002` 等分段，啟動器會自動續傳、校驗 SHA-256 並合併。
- 不要把分段檔改名；順序錯誤會合併失敗。

## 之後升級

有收入或願意綁卡後，再買網域並把下載切到 Cloudflare R2：官網網址從 `pages.dev` 換成自己的網域，下載改到 `download.你的網域`。官網程式不用重做，只改 `assets/app.js` 與 `downloads/latest.json`。
