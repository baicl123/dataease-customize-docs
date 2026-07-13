# R260204002 API 设计

> 刷新数据源缓存时同步清除 Schema 缓存（commit `9be7e601`）

## 接口变更说明

本需求不新增或变更对外接口，仅修改 `DatasourceServer.refreshCache` 的内部缓存清理实现。

## 受影响接口（既有）

### GET /datasource/refreshCache/{datasourceId}

行为变化：除删除根键 `CACHE_PREFIX + datasourceId` 外，额外通过 `SCAN` 批量删除所有 `CACHE_PREFIX + datasourceId + ":*"` 子键（即各 schema 表清单缓存），避免刷新后残留旧 schema 数据。

## 新增工具方法

`RedisCache.scanKeys(pattern)`（非阻塞扫描）：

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

> 相较既有 `keys(pattern)`，使用 `SCAN` 游标不会阻塞 Redis，适合生产环境大键空间。
