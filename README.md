# 自动事务表 · Personal Agenda

jyy《生成式软件工程》实验 1。后台接收 smail 通知，根据个人资料自动维护事务，手机上查看并确认对外操作。

## 工程底座

- [架构、数据边界与验收](docs/architecture.md)
- [HTTP API 契约](docs/api.md)
- Python 3.12 / FastAPI；计划以 SQLite 持久化。首版采用模块化单体，不引入向量库、消息中间件或浏览器自动化。

```sh
make setup
make check
make run
```

本地访问 `http://127.0.0.1:8000/docs` 或 `GET /healthz`。当前只有健康检查和只读 API 骨架；列表返回空结果，尚未接入邮箱、模型、数据库或手机 UI。不要对外网暴露当前原型。

CI 对 PR 和 main 运行检查；main 检查通过后交付容器镜像归档到 Actions artifacts（不部署、不发布到镜像仓库）。不要把个人资料、真实邮件、凭据或浏览器状态提交到 Git。
