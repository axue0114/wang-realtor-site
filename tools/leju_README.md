# 樂居實價登錄每月更新流程

樂居會擋雲端程式，所以由 Claude 用使用者 Mac 上 Chrome（Claude in Chrome，已登入樂居帳號）照一般瀏覽方式讀成交列表頁。
成交列表第 2 頁以後要登入；登入過期時請使用者自己在 Chrome 登入（勾「30天內免登入」），Claude 不經手密碼。

1. 在 Chrome 開 `https://www.leju.com.tw/price_list/桃園市?area=H333&oid=<任一社區代碼>&bType=0`。
2. 在該頁 `localStorage._map` 放社區對照表：`{社區名:{ln,area,oid}}`，由 `data/raw/leju.json` 的 `ln`、`a`、`o` 產生。
3. 清掉 `localStorage._st`、`localStorage._rows`，把 `tools/leju_step.js` 存進 `localStorage._step`，
   反覆執行 `await (new Function('return (async()=>{'+localStorage._step+'})()'))()`（每次之間等 2 秒），
   直到回傳 `DONE`。它會依序開每個社區的列表頁、讀表格、翻頁到兩年前（近兩年沒有成交就翻到五年前）。
   出現 `RETRY` 後仍 0 筆的頁面，最後再單獨補抓。
4. 彙整規則（在瀏覽器內算好再匯出，資料不整批轉載）：
   - 去掉「預售」列與重複列；期間內單價中位數的 75%～135% 以外視為特殊交易或離群，不採計。
   - `up` 拆車位均價＝採計成交單價平均；`pk` 車位均價＝每筆車位價 ÷ 車位數（依車位坪數估），再平均。
   - `d` 只留最近 6 筆：[年月, 樓層, 總價, 房屋坪, 拆車位單價, 車位價, 總坪]。
5. 結果存成 `data/raw/leju.json`，執行 `python3 tools/build_leju.py <擷取日>` 產生 `data/leju.js`。
6. 透過 Chrome 已登入的 GitHub 網頁上傳 `data/leju.js`、`data/raw/leju.json` 到 main。

社區範圍：A7 全部主力社區、A8 與 A9（林口文化三路一段・文化北路）百戶以上社區，加上網站物件所在社區。
要加社區：在樂居搜尋找到社區代碼（社區頁網址 /community/L…），加進 leju.json 再跑一次。
