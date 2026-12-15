# 基于Flask+Vue的校园闲置资源回收系统

**项目编号** `A-017`  
**技术栈** Flask / Vue

需要源码、SQL 或配套资料，请通过[领取说明](https://github.com/shiyecoder/project-showcase/blob/main/GET-PROJECT.md)里的微信或抖音联系，发送「领取项目 A-017，基于Flask+Vue的校园闲置资源回收系统」。具体材料以回复为准。

## 项目简介

本系统旨在为高校学生构建一个校园闲置资源回收平台，将传统的线下摆摊、微信群转让模式转变为线上化、可信化的闲置资源回收系统。系统分为学生用户端和管理员后台两部分。

**技术栈**　Python Flask（后端）+ MySQL（数据库）+ Vue3 + Element Plus（前端）。

为管理员提供商品、统计、消息、Trade、Announcement、分类等后台管理能力，保证基础数据可维护、业务记录可追溯。

#### 适用角色

- **学生用户**　注册登录后可发布闲置物品、浏览搜索、收藏、发起交易、留言沟通。
- **管理员**　管理用户、审核物品、管理分类、发布公告、查看数据统计。

#### 核心功能

**用户认证**

- **注册**　使用用户名/手机号注册，填写学号、姓名等信息。
- **密码修改**　支持修改密码功能。

查看和修改个人资料（姓名、联系方式、宿舍地址、头像等）。

**物品发布与管理**

- **发布闲置物品**　填写物品名称、选择分类、上传照片（图片上传组件）、描述新旧程度、设定价格、选择交易方式。
- **编辑物品信息**　修改已发布物品的详细信息。
- **删除物品**　删除已完成交易或不再出售的物品。
- **我的物品列表**　查看自己发布的所有物品状态（待审核/在售/已售出/已下架），支持分页。

**物品浏览与搜索**

- **分类浏览**　按书籍教材、电子产品、生活用品、服装鞋帽、运动器材等分类查找。
- **关键词搜索**　通过物品名称进行搜索。
- **物品详情查看**　查看物品详细信息、照片、发布者联系方式。
- **收藏物品**　对感兴趣的物品进行收藏。

**沟通交流**

- **在线留言**　给物品发布者留言询问详情。
- **我的消息**　查看收到的留言和回复。

**交易管理**

- **发起交易申请**　向卖家表达购买意向。
- **交易状态跟踪**　实时了解交易进展（待确认/已接受/已完成/已取消）。
- **确认交易完成**　交易完成后进行确认。
- **交易列表**　查看所有交易记录，支持分页和状态筛选。
- **交易详情**　查看交易详细信息。

查看管理员发布的平台公告和通知。

**数据统计看板（首页）**

- **用户注册趋势（折线图）**　展示近30天用户注册数量变化。
- **物品分类分布（饼图）**　展示各分类物品数量占比。
- **交易完成统计（柱状图）**　展示近7天每日完成交易数。
- **物品状态分布（饼图）**　展示各状态物品数量。
- **近7天新增物品趋势（折线图）**　展示每日新发布物品数。
- **热门分类交易排行（柱状图）**　展示各分类交易量排名。
- **平台概览数据卡片**　总用户数、总物品数、总交易数、待审核数。

**用户管理**

- **用户列表**　查看所有注册用户信息，支持分页和搜索。
- **启用/禁用用户**　管理用户账号状态。
- **查看用户详情**　查看用户发布的物品和交易记录。

**物品审核**

- **待审核物品列表**　查看所有新发布的物品，支持分页。
- **审核通过/拒绝**　检查物品信息合规性。
- **违规物品下架**　对不符合要求的物品进行下架。

**分类管理**

- **分类列表**　查看所有物品分类。
- **新增/编辑/删除分类**　维护物品分类体系。

**公告管理**

- **公告列表**　查看所有公告，支持分页。
- **发布公告**　编写并发布新公告。
- **编辑/删除公告**　管理已发布的公告。

#### 系统设计

请求自上而下穿过各层，返回值再自下而上封装。登录态校验通过装饰器注入到每个接口函数上。

## 界面截图

[![演示视频 00:02](https://raw.githubusercontent.com/shiyecoder/project-showcase/5ad9983a76d435fe94f93edc072fbd6611e673f4/assets/project-details/a-017/01.jpg)](https://raw.githubusercontent.com/shiyecoder/project-showcase/5ad9983a76d435fe94f93edc072fbd6611e673f4/assets/project-details/a-017/01.jpg)
[![演示视频 00:13](https://raw.githubusercontent.com/shiyecoder/project-showcase/5ad9983a76d435fe94f93edc072fbd6611e673f4/assets/project-details/a-017/02.jpg)](https://raw.githubusercontent.com/shiyecoder/project-showcase/5ad9983a76d435fe94f93edc072fbd6611e673f4/assets/project-details/a-017/02.jpg)

[![演示视频 00:16](https://raw.githubusercontent.com/shiyecoder/project-showcase/5ad9983a76d435fe94f93edc072fbd6611e673f4/assets/project-details/a-017/03.jpg)](https://raw.githubusercontent.com/shiyecoder/project-showcase/5ad9983a76d435fe94f93edc072fbd6611e673f4/assets/project-details/a-017/03.jpg)
[![演示视频 00:29](https://raw.githubusercontent.com/shiyecoder/project-showcase/5ad9983a76d435fe94f93edc072fbd6611e673f4/assets/project-details/a-017/04.jpg)](https://raw.githubusercontent.com/shiyecoder/project-showcase/5ad9983a76d435fe94f93edc072fbd6611e673f4/assets/project-details/a-017/04.jpg)

[![演示视频 00:32](https://raw.githubusercontent.com/shiyecoder/project-showcase/5ad9983a76d435fe94f93edc072fbd6611e673f4/assets/project-details/a-017/05.jpg)](https://raw.githubusercontent.com/shiyecoder/project-showcase/5ad9983a76d435fe94f93edc072fbd6611e673f4/assets/project-details/a-017/05.jpg)
[![用户注册界面](https://raw.githubusercontent.com/shiyecoder/project-showcase/5ad9983a76d435fe94f93edc072fbd6611e673f4/assets/project-details/a-017/06.jpg)](https://raw.githubusercontent.com/shiyecoder/project-showcase/5ad9983a76d435fe94f93edc072fbd6611e673f4/assets/project-details/a-017/06.jpg)

[![闲置物品发布界面](https://raw.githubusercontent.com/shiyecoder/project-showcase/5ad9983a76d435fe94f93edc072fbd6611e673f4/assets/project-details/a-017/07.jpg)](https://raw.githubusercontent.com/shiyecoder/project-showcase/5ad9983a76d435fe94f93edc072fbd6611e673f4/assets/project-details/a-017/07.jpg)
[![管理员数据分析看板界面](https://raw.githubusercontent.com/shiyecoder/project-showcase/5ad9983a76d435fe94f93edc072fbd6611e673f4/assets/project-details/a-017/08.jpg)](https://raw.githubusercontent.com/shiyecoder/project-showcase/5ad9983a76d435fe94f93edc072fbd6611e673f4/assets/project-details/a-017/08.jpg)

图片来自演示视频截帧、项目文档中的界面图。

### 演示视频

原项目包含演示视频。联系时发送「领取项目 A-017」，可一并询问对应视频。

[返回项目总目录](https://github.com/shiyecoder/project-showcase)
