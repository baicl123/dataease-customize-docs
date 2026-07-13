---
需求编号: R260204002
任务名称: 刷新数据源缓存时同步清除 Schema 缓存
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 功能拓展与增强
优先级: 5
登记人: 陈泽林
登记日期: 2026/2/4 16:49
开发跟进人: 陈泽林
测试跟进人: 董婉晴
commit-id:
  - 9be7e601
投产日期: 2026年2月5日
updated: 2026-07-10
关联Change:
  - CHG-021a
  - CHG-021b
  - CHG-021c
  - CHG-021d
  - CHG-021e
  - CHG-INFRA
---
# R260204002 - 刷新数据源缓存时同步清除 Schema 缓存
## 任务描述
清除数据源缓存的时候，将 schema 的缓存也进行清除。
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
数据源表结构缓存以 `CACHE_PREFIX + datasourceId` 为根键，但按 schema 拆分的子缓存键形如 `CACHE_PREFIX + datasourceId + ":<schema>"`。原 `refreshCache` 仅删除根键，导致各 schema 子缓存残留、刷新后读取到旧 schema 表清单。
方案：在 `DatasourceServer.refreshCache` 中，先用 `SCAN` 命令（非阻塞）扫描 `CACHE_PREFIX + datasourceId + ":*"` 的全部子键并批量删除，再保留原有根键删除。为此在 `RedisCache` 工具类中新增 `scanKeys(pattern)` 方法（基于 `RedisCallback` + `ScanOptions`，避免 `keys` 命令在大键空间下阻塞 Redis）。
涉及原版文件：
- `core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`
- `core/core-backend/src/main/java/io/dataease/modify/utils/redis/RedisCache.java`
---
## 数据库设计
无数据库变更。
---
## API设计
无新增/变更接口，仅 `refreshCache` 内部清理逻辑变化（接口签名与行为对外一致）。详见 [api.md](api.md)。
---
## 前端设计
无前端代码变更。
---
## 后端设计
- `DatasourceServer.refreshCache`：
  ```java
  Collection<String> keys = redisCache.scanKeys(CACHE_PREFIX + datasourceId + ":*");
  if (keys != null && !keys.isEmpty()) {
      redisCache.deleteObject(keys); // 批量删除所有匹配的缓存键
  }
  redisCache.deleteObject(CACHE_PREFIX + datasourceId); // 保留原有根键删除
  ```
- `RedisCache.scanKeys(pattern)`：使用 `redisTemplate.execute(RedisCallback)` + `ScanOptions.scanOptions().match(pattern).count(1000)` 游标扫描，收集键名返回 `Set<String>`；相比 `keys(pattern)` 不会阻塞 Redis。
---
## 实现记录
commit `9be7e601`（主题：清除缓存的时候将 schema 的缓存也进行清除，作者 czl，2026-02-04）：
- `DatasourceServer.java`：`refreshCache` 改用 `scanKeys` 批量删除 schema 子缓存。
- `RedisCache.java`：新增 `scanKeys(final String pattern)` 方法（引入 `Cursor`、`RedisCallback`、`ScanOptions`）。
关键代码：
```java
public Collection<String> scanKeys(final String pattern) {
    Set<String> keys = new HashSet<>();
    redisTemplate.execute((RedisCallback<Object>) connection -> {
        ScanOptions options = ScanOptions.scanOptions().match(pattern).count(1000).build();
        Cursor<byte[]> cursor = connection.scan(options);
        while (cursor.hasNext()) {
            keys.add(new String(cursor.next()));
        }
        return null;
    });
    return keys;
}
```
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：测试跟进人 董婉晴，测试状态 已完成，测试完成日期 2026/3/4 10:40。
- UAT（L6）：（待补充）
---
## Review 记录
（Agent 不生成 Review 内容，留空待人工补充）
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
- 关联 Change：CHG-021a~e / CHG-INFRA
---
