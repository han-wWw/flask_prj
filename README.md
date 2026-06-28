# Flask + Vue 项目管理功能

本仓库保存“工程基础与创新设计B”课程项目中新增的项目管理模块代码。代码从现有教学系统中按功能范围整理，只包含项目管理相关文件，不包含环境变量、日志、缓存、构建产物、依赖锁文件或课程报告。

## 功能概述

- 查询未软删除的项目列表，并按 `Id` 倒序显示；
- 按项目名称模糊搜索，按项目状态精确筛选；
- 查询项目详情；
- 新增和修改项目核心字段；
- 通过写入 `DeleteTime` 实现软删除；
- 记录创建人、更新人及创建、更新时间；
- 前端提供查询表单、数据表格、新增/修改弹窗和删除确认。

## 目录结构

```text
flask_back/src/
├── apps/routes/project_info_routes.py
├── apps/schemas/project_info_vm.py
├── db/models/project_info.py
└── db/services/project_info_service.py

VueProjectFront/src/
├── api/project/index.ts
└── views/project/index.vue
```

## 接口说明

| 方法 | 路径 | 功能 |
| --- | --- | --- |
| `GET` | `/project/list` | 查询列表，支持 `PrjName`、`PrjStatus` |
| `GET` | `/project/{id}` | 查询详情 |
| `POST` | `/project/` | 新增项目 |
| `PUT` | `/project/{id}` | 修改项目 |
| `DELETE` | `/project/{id}` | 软删除项目 |

## 集成方式

1. 将后端四个 Python 文件放入原项目相同目录。
2. 在后端 `src/apps/__init__.py` 的蓝图导入区域加入：

   ```python
   from apps.routes.project_info_routes import *
   ```

3. 将前端页面和 API 文件放入对应目录，并在前端路由子项中注册：

   ```ts
   {
     path: '/project',
     name: 'projectIndex',
     component: () => import('/@/views/project/index.vue'),
     meta: {
       title: '项目管理',
       isHide: false,
       isKeepAlive: true,
       auth: ['base'],
       icon: 'el-icon-document',
     },
   }
   ```

4. 按项目提供的 `project_info` 建表语句准备 MySQL 数据表，并确认 Vite 代理能够把请求转发到 Flask 服务。

## 技术栈

- 前端：Vue 3、TypeScript、Element Plus、Axios；
- 后端：Flask、Pydantic、SQLAlchemy；
- 数据库：MySQL / InnoDB。

## 当前限制

- `ProjectInfoReq` 目前只覆盖项目名称、编号、状态和经理，类型、描述、金额、备注等扩展字段仍需补齐；
- 前端已有分页控件，但后端当前未执行真正分页；
- 创建人和更新人暂时使用固定值 `admin`，尚未接入当前登录用户；
- 前端金额允许两位小数，而数据库为 `DECIMAL(10,0)`，需要统一精度规则；
- 本仓库是课程功能代码最小集，需放回原项目后进行完整联调。
