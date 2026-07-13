# R260204001 API 设计

> Excel 数据源新增权限默认放开（commit `ded45905`）

## 接口变更说明

本需求不新增或变更后端接口，仅改变前端在调用既有「保存数据源权限」接口时提交的 `includeTables` 字段取值逻辑。

## 受影响接口（既有的数据源权限保存）

前端 `authDrShare.vue` 的 `submitForm` 在提交 `sysAuthDrShares` 列表时，对 Excel 类型数据源将 `includeTables` 固定为 `.*`：

```js
const includeTablesValue = currentDsType.value.includes('Excel') ? '.*' : tag.value.includeTables
```

提交给后端的单条权限对象结构（未变）：

```json
{
  "<type>Id": "<id>",
  "includeTables": ".*",            // Excel 场景强制
  "excludeTables": "...",
  "authObjType": "<type>",
  "isPerm": "...",
  "authDetails": "..."
}
```

后端按既有逻辑存储 `includeTables = ".*"`，即对该 Excel 数据源的所有表放行。
