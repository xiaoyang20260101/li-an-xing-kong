# 《漓暗星空》免費版更新指南

結論：架設好之後可以更新，而且不用重做網站。官網內容更新靠 GitHub 推送自動部署；PC 客戶端更新靠新的 GitHub Release 與 `latest.json`，玩家只下載有變更的 package，不必每次重下整個遊戲。

## 一、官網更新

適用：改首頁文字、公告、圖片、版本說明、下載按鈕、FAQ。

1. 修改官網檔案，例如 `index.html`、`assets/styles.css`、`assets/app.js` 或圖片。
2. 把變更推送到 GitHub repo。
3. Cloudflare Pages 會自動重新部署，幾分鐘內 `*.pages.dev` 網站就會更新。
4. 更新後打開網站檢查：首頁、封面小動畫、下載按鈕、手機版排版是否正常。

注意：官網只放網頁與小圖檔；單檔請保持小於 25 MiB。遊戲安裝檔不要放進官網 repo。

## 二、PC 客戶端更新

適用：新地圖、新角色、修 bug、平衡調整、活動資源。

建議把遊戲拆成多個 package zip，例如：

- `base.zip`：主程式、共用 UI、基礎系統
- `map_xingyu_town.zip`：星語鎮
- `map_forest_valley.zip`：森林山谷
- `characters.zip`：角色模型與動畫
- `audio.zip`：音樂與音效

每次更新只重新打包有變更的 package。玩家更新時，工具會比對 SHA-256；沒變的 package 直接跳過，有變的才下載。

### 發布新版本步驟

1. 在 Unity 打包新版 PC 客戶端，依模組輸出 package zip。
2. 把 package zip 放進同一個資料夾，例如 `packages/`。
3. 執行：

```bash
python tools/make_packages.py --input-dir packages --version 0.1.1 --repo xiaoyang20260101/li-an-xing-kong --out release-out
```

4. 到 GitHub 建立新的 Release tag，例如 `v0.1.1`。
5. 上傳 `release-out` 裡的分段檔與 `latest.json`。
6. 把新的 `latest.json` 同步回官網 repo 的 `downloads/latest.json`，並更新官網版本文字。
7. 用 `tools/update_client.py` 測試一次更新，確認能下載、校驗、解壓與啟動。

`make_packages.py` 會自動計算 SHA-256；單一 package 超過 1.9 GiB 時，會切成小於 GitHub Releases 2 GiB 限制的分段檔。

## 三、玩家更新體驗

正式版啟動器會讀取 `latest.json`，再讀取玩家電腦裡的 `installed.json`：

- package 的 SHA-256 相同：跳過，不下載。
- package 不存在或 SHA-256 不同：下載該 package 的分段檔。
- 下載中斷：保留已下載部分，下次續傳。
- 下載完成：校驗每個分段與完整 package；校驗失敗就重下錯誤分段。
- 校驗通過：安全解壓到遊戲資料夾，並更新 `installed.json`。

這樣小更新通常只下載幾十到幾百 MB，不必重下數 GB 的完整遊戲。

## 四、回滾與舊版本

GitHub Releases 的舊版本不要刪。保留 `v0.1.0`、`v0.1.1`、`v0.1.2` 等 tag，方便回滾。

如果新版出問題：

1. 先把官網 `downloads/latest.json` 改回上一版。
2. 官網下載按鈕改回上一版 Release。
3. 發公告說明暫時回滾與修復時間。
4. 修好後再發新 tag，例如 `v0.1.3`，不要覆蓋壞掉的 `v0.1.2`。

## 五、不要覆蓋的東西

- 不要覆蓋已發布的 Release 檔案；修 bug 就開新版本號。
- 不要把不同版本的分段檔混在一起；檔名與 `latest.json` 必須對應同一 tag。
- 不要手改 SHA-256；校驗碼一律由工具產生。
- 不要刪除舊 Release，除非確定沒有玩家需要回滾。
- 不要把密碼、金鑰、未公開原始碼放進公開 repo。

## 六、版本號建議

- `0.1.0`：第一個可下載測試版
- `0.1.1`：小修 bug
- `0.2.0`：新增地圖、角色或重要系統
- `1.0.0`：正式版

每次更新都寫 Release Notes：新增什麼、修了什麼、玩家需要下載多大、是否需要重新登入或清快取。
