# ColoCare FastAPI

![Tests](https://github.com/rouxchencode/colocare-fastapi/actions/workflows/test.yml/badge.svg)

大腸癌飲食管理系統的後端 API，使用 FastAPI + PostgreSQL 重新實作（原版為 Laravel + MySQL）。

## 前端畫面

前端用 Vue 3 + Vite 串接本 API：[colocare-vue](https://github.com/rouxchencode/colocare-vue)

![前端畫面](docs/screenshot.png)

## 技術

- Python、FastAPI
- PostgreSQL
- SQLAlchemy（ORM）、Pydantic（資料驗證）
- JWT（登入驗證）、bcrypt（密碼雜湊）
- pytest、GitHub Actions（測試與 CI）

## 功能

- 使用者註冊（密碼以 bcrypt 雜湊後存入資料庫，不存明碼）
- 使用者登入，成功後發出 JWT access token
- 食物資料（food）的查詢、搜尋（公開，不用登入）
- 食物資料的新增、修改、刪除（需要登入，沒帶 token 會回傳 401）
- 自動產生的 API 文件（`/docs`）

## API 一覽

| 方法 | 路徑 | 說明 | 需要登入 |
| --- | --- | --- | --- |
| POST | `/users` | 註冊 | 否 |
| POST | `/login` | 登入，取得 token | 否 |
| GET | `/foods/` | 食物列表 | 否 |
| GET | `/foods/search` | 搜尋食物 | 否 |
| GET | `/foods/{food_id}` | 查詢單筆食物 | 否 |
| POST | `/foods/` | 新增食物 | 是 |
| PUT | `/foods/{food_id}` | 修改食物 | 是 |
| DELETE | `/foods/{food_id}` | 刪除食物 | 是 |

## 登入驗證流程

1. 用 `POST /users` 註冊帳號
2. 用 `POST /login` 送出 email 與密碼，取得 `access_token`
3. 呼叫需要登入的路由時，在 Header 帶上 `Authorization: Bearer <access_token>`
4. 伺服器檢查 token，正確才執行，沒有或錯誤回傳 401

在 `/docs` 頁面可以直接測試：點右上角 **Authorize**，輸入 email（填在 username 欄）與密碼，登入後再操作有鎖頭的路由。

## API 文件截圖

![ColoCare API 文件](docs/FastAPI.png)
![ColoCare API 文件](docs/count-by-user.png)
![ColoCare API 文件](docs/list-with-owner.png)

## 安裝與啟動

```bash
git clone https://github.com/rouxchencode/colocare-fastapi.git
cd colocare-fastapi
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # 再改成你自己的資料庫帳密與 SECRET_KEY
uvicorn app.main:app --reload
```

啟動後開啟 http://127.0.0.1:8000/docs 查看 API 文件。

## 使用 Docker 啟動

需要先安裝 Docker Desktop（Windows 請開啟 WSL 2 整合）。

```bash
docker compose up --build
```

啟動後：

- API 文件：http://localhost:8000/docs
- 資料庫：PostgreSQL 16（容器內服務名稱 `db`，資料存在 `pgdata` volume）

背景執行與停止：

```bash
docker compose up -d
docker compose down
```

資料表會在 API 啟動時由 `Base.metadata.create_all` 自動建立。

## Testing

- 測試工具：pytest + FastAPI TestClient
- 執行方式：

```bash
pytest
```

- CI：使用 GitHub Actions，每次 push 自動執行測試，並以 PostgreSQL service container 作為測試資料庫

## 雲端部署（AWS EC2）

使用 Docker Compose 將 FastAPI 與 PostgreSQL 部署到 AWS EC2（Ubuntu）。

- 安全群組：SSH (22) 只開放自己的 IP，API (8000) 對外開放
- 資料庫連接埠不對外開放
- `SECRET_KEY` 放在伺服器的 `.env`，不上傳 GitHub

啟動方式：

    echo "SECRET_KEY=$(openssl rand -hex 32)" > .env
    docker compose up -d --build

![部署畫面](docs/aws-deploy.png)


## 作者

Roux