# Issue #1 需求文档（Spec）

## 目标
在 `app/main.py` 新增无参数 `GET /info` 接口，返回项目基本信息
`{"name": "grape-demo", "version": "1.0.0", "description": "Grape 多 Agent 自动开发演示项目"}`。

## 范围
- 修改 `app/main.py`：新增 `GET /info` 路由处理函数，返回固定 JSON。
- 保持 `GET /`（`{"message": "Hello, World!"}`）与 `GET /health`（`{"status": "ok", "service": "hello-fastapi"}`）行为不变。
- 不修改 `requirements.txt`，不新增任何依赖。

## 不在范围
- 不新增查询参数、认证、持久化、动态配置、部署/CI/CD/监控/数据库集成。
- 演示到 QA 评审为止：PR 待人工审核，不合并、不部署。

## 验收标准
- `python3 -m py_compile app/main.py` 通过。
- `GET /info` 返回 HTTP 200 及约定 JSON。
- `GET /` 返回 `{"message": "Hello, World!"}`；`GET /health` 返回 `{"status": "ok", "service": "hello-fastapi"}`。
- 不新增依赖（`requirements.txt` 无变更）。
- PR 记录 `/`、`/health`、`/info` 三个接口的验证结果。
- 保留 PR 待人工审核，不合并、不部署。