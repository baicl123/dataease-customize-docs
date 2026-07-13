---
需求编号: R25103102
任务名称: 登录超时跳转/login 修复
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2025/10/31 9:35
开发跟进人: 陈泽林
测试跟进人: ""
投产日期: 2026年1月8日
commit-id:
  - 80994149
updated: 2026-07-13
关联Change:
  - CHG-002
  - CHG-FE-008
---
# R25103102 - 登录超时跳转/login 修复
## 任务描述
DataEase 登录超时之后，自动退回到的是 `/index` 页面（404），而不是登录页面。
## 背景
Token 校验在 `TokenFilter` 中通过 `try { … } finally { UserUtils.clearUserInfo(); }` 实现，校验异常在 `finally` 之后才抛出，前端 axios 拦截器在收到 401 后将 `location.href` 设为 `/login`（Hash 路由模式下应为 `/#/login`），导致跳转到不存在的 `/index` 路径。
## 目标
登录超时/Token 失效时，正确返回 401 并跳转到登录页（`/#/login`）。
## 设计方案
- 后端 `TokenFilter`：将 `finally` 中的清空逻辑改为 `catch (Exception e)` 中设置响应状态 401 并 return，确保异常被正确处理、不再穿透到前端造成错误跳转。
- 前端 axios：`location.href = '/login'` 改为 `'/#/login'`（匹配 Hash 路由模式）。
## 数据库设计
无数据库结构变更。
## API设计
无新增或变更的 HTTP 接口（仅 Token 校验过滤器的异常处理分支调整）。
## 前端设计
文件：`core/core-frontend/src/config/axios/service.ts`（CHG-FE-008）
- 响应拦截器 401 分支：`location.href = '/login'` → `location.href = '/#/login'`。
## 后端设计
文件：`core/core-backend/src/main/java/io/dataease/modify/auth/filter/TokenFilter.java`（CHG-002）
- 新增 import：`io.dataease.modify.common.HttpStatus`、`io.dataease.modify.exception.ServiceException`。
- 原 `try { … } finally { … }` 改为 `try { … } catch (Exception e) { e.printStackTrace(); res.setStatus(SC_UNAUTHORIZED); return; } finally { UserUtils.clearUserInfo(); }`，使校验异常即返回 401。
## 实现记录
> 以下基于 `git show 80994149`（commit message：`修复登录跳转/login问题`，作者 czl，2025-11-24）的真实改动：
- `TokenFilter.java`：`validate(token)` 失败时不再依赖 `finally` 之后的异常传播，而是在 `catch` 中直接 `setStatus(SC_UNAUTHORIZED)` 并 `return`。
- `service.ts`：401 跳转目标由 `/login` 改为 `/#/login`。
## 测试与验收
- 登录态过期后访问受保护接口：前端正确跳转至登录页（`/#/login`），不再出现 `/index` 404。
- 回归：正常登录、鉴权通过流程不受影响。
## Review 记录
（待补充，本需求不单独生成 review.md）
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 源码：`core/core-backend/src/main/java/io/dataease/modify/auth/filter/TokenFilter.java`
