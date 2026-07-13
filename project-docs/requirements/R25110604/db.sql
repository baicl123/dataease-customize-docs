-- R25110604 数据库相关说明
-- 本需求无 DDL（无建表/改表脚本纳入仓库）。以下为 H2 数据源配置片段（来自 application-standalone.yml）。

-- H2 连接配置（Excel 类型数据源改由此嵌入式/TCPIP 库承载，不再在业务 MySQL 建表）
h2:
  datasource:
    url: jdbc:h2:tcp://localhost:9092/test;AUTO_RECONNECT=TRUE;MODE=MySQL;CASE_INSENSITIVE_IDENTIFIERS=TRUE;DATABASE_TO_UPPER=FALSE
    username: sa
    password:

-- 说明：
-- 1. H2 表由代码运行时通过 H2DatabaseUtils 自动创建（无 DDL 脚本）。
-- 2. Excel 数据落地由"MySQL 建表"改为 H2，H2 表结构与 Excel 字段定义一致，由 H2EngineProvider 生成。
-- 3. DatasourceConfiguration 中 H2 在 Calcite 下的字段包裹符改为反引号 `（commit 2953715f）。
