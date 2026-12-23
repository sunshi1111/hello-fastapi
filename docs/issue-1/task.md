# Issue #1 任务拆解（Task）

1. [x] 需求文档与方案设计（`docs/issue-1/spec.md`、`plan.md`、`task.md`）。
2. [x] 编写回归测试 `tests/test_api.py`（/、/health、/info 三端点，标准库 unittest + urllib 起 uvicorn）。
3. [x] 先运行测试确认 `/info` 用例变红（404，Ran 3 tests / FAILED errors=1）。
4. [x] 在 `app/main.py` 新增 `GET /info` 最小实现。
5. [x] `python3 -m py_compile app/main.py` 通过；运行完整测试转绿（Ran 3 tests, OK）。
6. [ ] 自审查（5 轴 + 开源前置增量检查）。
7. [ ] 提交分支、创建 PR（base=main）、Issue 评论告知、A2A 通知 QA、`grape tasks complete` 收尾。