# HTTP API v1

当前可调用的接口见本地 `/docs` 或 `/openapi.json`。未实现的接口是约定草案，不会返回模拟成功。

| 方法和路径 | 约定 | 状态 |
|---|---|---|
| `GET /healthz` | `200 {"status":"ok"}`，仅表示进程存活 | 已实现 |
| `GET /api/v1/agenda` | `200 {"items": [...]}`；每项含 `id`, `title`, `kind`, `status`, `when`, `location`, `revision` | 已实现空列表骨架 |
| `GET /api/v1/agenda/{id}` | 事务字段 + 来源引用及变更历史；找不到返回 `404` | 计划 |
| `POST /api/v1/agenda/{id}/corrections` | `revision` + `changes`；返回新版本，版本过期返回 `409` | 计划 |
| `GET /api/v1/actions/{id}` | 动作版本、目标、关键字段、后果与状态 | 计划 |
| `POST /api/v1/actions/{id}/approve` | 提交 `revision` 与 `payload_digest`；成功返回 `202`，版本不匹配返回 `409`。执行结果通过动作查询，不能用 `202` 当作收据 | 计划 |

`kind` 为 `attendance`（到场）、`deadline`（截止）、`waiting`（等待）。`status` 为 `open`、`needs_review`、`done`、`cancelled`。`when` 用带时区的 ISO 8601 时间；未确认时为 `null`。`revision` 是单条记录的单调递增整数。

对外开放前加认证。来源摄取走后台 worker，不通过公开 HTTP 上传原始邮件。发送与提交是独立动作；同一动作版本重复确认不得触发第二次执行。
