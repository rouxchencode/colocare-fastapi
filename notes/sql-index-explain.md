# SQL Index 與 EXPLAIN 實驗

## 實驗
建立 orders 表，塞入 10 萬筆資料，查詢 `WHERE user_id = 500`。

| | 沒 index | 有 index |
|---|---|---|
| type | ALL | ref |
| key | NULL | idx_user_id |
| rows | 100074 | 87 |

## 結論
沒有 index 時要全表掃描約 10 萬筆。對 user_id 加 index 後，只需檢查 87 筆。

## EXPLAIN 是什麼
用來看 MySQL 怎麼執行查詢，可以判斷有沒有用到 index。

## Index 不是越多越好
index 能加快查詢，但會讓新增、修改、刪除變慢，也會多佔空間。所以只對常用在 WHERE 的欄位建 index。