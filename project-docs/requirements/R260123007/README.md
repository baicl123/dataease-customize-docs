---
需求编号: R260123007
任务名称: 解除 JVM 上传文件大小限制
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 性能优化
优先级: 5
登记人: 白春礼
登记日期: 2026/1/30 17:09
开发跟进人: 陈泽林
测试跟进人: 陈泽林
commit-id:
  - f62c5d49
投产日期: 2026年2月5日
updated: 2026-07-10
关联Change:
  - CHG-UASS-AD
  - CHG-CFG-UASS
---
# R260123007 - 解除 JVM 上传文件大小限制
## 任务描述
用户上传 EXCEL 报错：`Maximum upload size exceeded`。
腾讯文档备注：需同步在 nginx 修改 `client_max_body_size 0`（不限制）。本需求仅覆盖应用层（Spring Boot）配置变更，nginx 侧由运维另行处理。
---
## 背景
> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充）
---
## 目标
> **说明（Agent）**：本章节由人工编写，用于描述目标。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充）
---
## 设计方案
仅修改 Spring Boot 内嵌容器对 multipart 上传的大小上限：将 `max-file-size` 与 `max-request-size` 由 `2048MB` 改为 `-1`（表示不限制），从而解除 JVM/应用层对上传文件大小的限制。
注意：应用层放开后，实际可用上限还受反向代理（nginx `client_max_body_size`）与网关约束，需配套调整，否则仍可能在前置层被拦截。
涉及原版文件：
- `core/core-backend/src/main/resources/application.yml`
---
## 数据库设计
无数据库变更。
---
## API设计
无新增接口。仅影响 multipart 上传请求的解析阶段（如 Excel 数据源上传）。详见 [api.md](api.md)。
---
## 前端设计
无前端代码变更。上传交互沿用既有逻辑，仅后端不再因体积超限而拒绝。
---
## 后端设计
- `application.yml` 中 `spring.servlet.multipart`：
  - `max-file-size: 2048MB` → `-1`
  - `max-request-size: 2048MB` → `-1`
`-1` 在 Spring Boot 中表示无限制（不强制校验大小）。
---
## 实现记录
commit `f62c5d49`（主题：解决 jvm 上传文件大小的限制，作者 czl，2026-02-04）：
- `application.yml`：上述两处 multipart 大小配置由 `2048MB` 改为 `-1`。
关键配置（修改后）：
```yaml
spring:
  servlet:
    multipart:
      max-file-size: -1
      max-request-size: -1
```
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：测试跟进人 陈泽林，测试状态 已完成，测试完成日期 2026/2/4 16:56。
- UAT（L6）：投产日期 2026/2/5；nginx `client_max_body_size 0` 由运维配套修改（见腾讯文档备注）。
---
## Review 记录
（Agent 不生成 Review 内容，留空待人工补充）
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
- 关联 Change：CHG-UASS-AD / CHG-CFG-UASS
---
