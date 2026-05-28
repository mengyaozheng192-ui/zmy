🐟 鱼类智能选苗与种质优化系统 V1.0

基于 Vue3 + FastAPI 的水产育种全流程管理平台

🎯 挑战杯省级三等奖项目・已开源

📖 项目简介

本项目是一套面向水产育种行业的全流程数字化管理系统，旨在解决传统选苗过程中亲本管理混乱、谱系追溯困难、配种方案依赖经验、生长数据无法量化分析等痛点。

系统实现了从亲本档案、三代谱系追溯、智能配种推荐、繁殖批次管理到生长曲线监测、操作日志审计的一站式解决方案，帮助育种人员提升选苗效率、优化种质品质、降低人工成本。

✨ 主要功能

🔐 用户登录与权限控制

账号密码登录 + Token 鉴权

路由守卫实现页面权限拦截

支持多用户角色管理

📊 数据看板

核心指标统计（亲本总数、标记个体数、AI 分选准确率、种质优化提升率）

年度种质评分趋势图、优良性状分布饼图

🐟 亲本管理

亲本档案全生命周期管理（新增 / 编辑 / 删除 / 查询）

芯片 ID、性别、年龄、健康评分、状态记录

健康评分自动分级标签展示

🌳 三代谱系追溯

可视化树形图展示家族遗传关系

样本切换全局联动（热力图、雷达图、统计卡片）

家族平均健康分与等级评估

🧬 智能配种推荐

自动雌雄分组与匹配度计算

基于健康评分的最优配对方案推荐

配对热力图与多维度对比雷达图

📈 繁殖批次管理

产卵量、孵化率、子代存活数据记录

批次趋势图表与统计分析

批次追溯与异常预警

📉 生长曲线监测

体长 / 体重双轴生长曲线

鱼苗个体生长数据可视化

生长异常状态标记与分析

📝 操作日志审计

全流程用户操作记录

操作趋势与类型分布统计

日志导出与查询

🛠️ 技术栈

前端

框架：Vue 3 + Vite

UI 组件库：Element Plus

图表可视化：ECharts

路由：Vue Router 4.x

语言：JavaScript / HTML / CSS

后端

框架：FastAPI

ORM：SQLAlchemy

数据库：SQLite

图表生成：Matplotlib

语言：Python 3.9+

fish-seed-system/

├── frontend/                # 前端项目（Vue3 + Vite）

│   ├── index.html           # HTML 入口文件

│   ├── vite.config.js       # Vite 构建配置

│   ├── package.json         # 依赖清单

│   ├── package-lock.json    # 依赖版本锁文件

│   ├── src/

│   │   ├── main.js          # 项目入口

│   │   ├── App.vue          # 根组件

│   │   ├── api/             # 接口请求模块

│   │   │   ├── dashboard.js # 数据看板接口

│   │   │   └── login.js     # 登录接口

│   │   ├── components/      # 公共组件

│   │   │   ├── BaseChart.vue # 通用图表组件

│   │   │   └── Layout.vue    # 页面布局组件

│   │   ├── router/          # 路由配置

│   │   │   └── index.js

│   │   ├── utils/           # 工具函数（截图中为目录）

│   │   └── views/            # 页面组件

│   │       ├── Login.vue                 # 登录页

│   │       ├── dashboard.vue             # 数据看板

│   │       ├── Parents.vue               # 亲本管理

│   │       ├── Pedigree.vue              # 谱系追溯

│   │       ├── Breed.vue                 # 智能配种

│   │       ├── Batch.vue                # 繁殖批次管理

│   │       ├── IndividualTracking.vue   # 个体标记追溯

│   │       ├── IntrusionAnalysis.vue    # 生长曲线分析

│   │       ├── TracePage.vue            # 鱼苗全链条追溯

│   │       ├── SeedSelectionOverview.vue # 亲本总览

│   │       ├── Logs.vue                 # 操作日志

│   │       ├── Settings.vue             # 系统设置

│   │       ├── SystemSettings.vue       # 系统配置

│   │       └── Notfound.vue             # 404 页面

│

├── backend/                 # 后端项目（FastAPI + Python）

│   ├── main.py              # FastAPI 主入口

│   ├── database.py          # 数据库连接配置

│   ├── models.py            # 数据模型定义

│   ├── modules.py           # 业务模块（谱系/生长曲线）

│   └── requirements.txt     # Python 依赖清单

│

└── README.md                # 项目说明文档

🚀 快速启动

1. 后端启动
   
bash

运行

cd backend

pip install -r requirements.txt

python main.py

后端服务默认运行在 http://127.0.0.1:8000

3. 前端启动
   
bash

运行

cd frontend

npm install

npm run dev

前端项目默认运行在 http://localhost:5173

📜 项目亮点

全流程数字化：覆盖亲本 - 谱系 - 配种 - 批次 - 生长 - 日志全链路

数据驱动决策：健康评分模型 + 智能配种算法，替代经验判断

可视化交互：谱系树、热力图、雷达图、生长曲线多维度展示

轻量易部署：前后端分离架构，SQLite 数据库开箱即用

开源可扩展：模块化设计，支持功能二次开发与定制

🏆 项目荣誉

荣获 “挑战杯” 四川省省级三等奖
