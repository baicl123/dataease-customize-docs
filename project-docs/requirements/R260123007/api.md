# R260123007 API 设计

> 解除 JVM 上传文件大小限制（commit `f62c5d49`）

本需求不涉及新增或变更业务接口，仅调整 Spring Boot 内嵌容器的 multipart 上传解析上限。

## 影响范围

所有通过 `multipart/form-data` 上传文件的请求（典型如 Excel 数据源文件上传）不再受 `2048MB` 上限约束。

## 配置变更

`core/core-backend/src/main/resources/application.yml`：

```yaml
spring:
  servlet:
    multipart:
      max-file-size: -1      # 原 2048MB
      max-request-size: -1   # 原 2048MB
```

> 说明：`-1` 在 Spring Boot 中表示不限制上传大小。实际可用上限还需前置 nginx（`client_max_body_size 0`）与网关配合放开。
