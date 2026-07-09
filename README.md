# DataEase 定制开发（二次开发）分析

本仓库用来分析二次开发。

二次开发的目的是：完善登录认证和权限管理体系。

**登录认证**

包括：

- 支持多种登录方式
- 支持API-KEY认证（免用户登录）

**权限管理**

包括：

- 菜单、功能权限：RBAC
- 资源权限：包括ACL、ABAC
- 数据集：行、列权限
- 数据源：表级、字段级权限

二次开发应**尽量**遵守**低侵入**原则，目的是为了能够不定期进行升级（即同步dataease官方新版）。

## 当前分析版本

**DataEase v2.10.7**

此版本为二次开发基础版本，以后会考虑升级合并官方最新版本（如v2.10.25）。

## 参考内容

### 代码仓库

以下为相关代码仓库。注意你只能读，不可以修改：
- `~/workspace/code/references/dataease`：v2.10.7 原版代码
- `~/workspace/code/projects/v2`：有多个分支
  - develop：基于v2.10.7 二开的版本
  - baseline/v2.10.7：也是v2.10.7 原版代码
  - dev-vs-v2.10.7：是基于develop创建的分支，其实就是新增了study-docs和study-tmp-docs两个目录

### 知识库说明

以下两个知识库你只可以读，不可以修改：
- `~/workspace/notes/dataease-source-knowledge-base`：v2.10.7 SKB（源码知识库）
- `~/workspace/code/projects/v2/study-docs`：在dev-vs-v2.10.7分支中，是由AI经过代码比对（develop与baseline/v2.10.7）盘点出的现有二开发的内容。

### 二开任务清单

我找到了二开任务清单，在腾讯文档中：目录【NS-BI】，文档名称【数据查询系统-事项跟踪】，Sheet名称【todo_20260709】。

文档关键信息说明：
- A列是需求ID，即任务ID，或者叫CHANGE-ID。
- B列是系统，其中“BI”表示本项目（基于DataEase二次开发的系统代号，也就上面的v2仓库）。
- H列是需求描述，就是描述任务，这是关键信息，如果没有commit-id，你可以根据这个描述信息来识别改动；一般问题类的需求，在I列会有截图。
- J列，只有“已投产”状态是已完成的二次开发任务。
- N列忽略。
- R列，commit-id，非常关键，你可以根据这个找到改动的代码。但是不是所有的任务都有填commit-id。所以，对于没有commit-id，你还是得分析需求描述。
- V列，L2是指SIT测试环境。
- Z列，L6是指UAT测试环境。
- AA列是备注，也有参考意义。

## 产出物

这个目录用于你维护文档、知识库：
- `~/workspace/notes/dataease-customize`：二开文库【你的工作目录，可写】


