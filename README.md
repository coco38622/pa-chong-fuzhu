# Enterprise Next.js App

企业级标准的 Next.js 全栈应用，使用现代化的技术栈构建，集成了网页爬虫、快手 sigi3 参数计算等功能。

## 技术栈

- **Next.js 15+** - React 框架，使用 App Router
- **TypeScript** - 类型安全的 JavaScript
- **Tailwind CSS** - 实用优先的 CSS 框架
- **Prisma ORM** - 现代化的数据库 ORM
- **PostgreSQL** - 关系型数据库（使用 Neon 云数据库）
- **NextAuth.js** - Next.js 的身份认证解决方案
- **Cheerio** - HTML 解析库，用于网页爬虫
- **Python** - 用于复杂算法计算和逆向工程
- **FastAPI** - Python 高性能 API 框架，用于 sig3 服务

## 项目结构

```
.
├── app/                      # Next.js App Router 目录
│   ├── api/                  # API 路由
│   │   ├── auth/            # 认证相关 API
│   │   │   ├── [...nextauth]/route.ts  # NextAuth 路由
│   │   │   └── register/route.ts      # 注册 API
│   │   ├── kwaishou/        # 快手相关 API
│   │   │   ├── sig3/route.ts           # 快手 sigi3 参数计算（新，带智能缓存）
│   │   │   └── sigi3/route.ts         # 快手 sigi3 参数计算（旧，子进程调用）
│   │   ├── logs/            # API 日志
│   │   ├── scrape/          # 网页爬虫 API
│   │   ├── stats/           # 统计数据
│   │   └── user/            # 用户信息
│   ├── login/               # 登录页面
│   ├── register/            # 注册页面
│   ├── globals.css          # 全局样式
│   ├── layout.tsx           # 根布局
│   └── page.tsx             # 首页
├── components/              # React 组件
│   ├── Navbar.tsx           # 导航栏
│   ├── Hero.tsx             # Hero 区域
│   ├── Pricing.tsx          # 定价卡片
│   ├── SessionProvider.tsx   # NextAuth Session Provider 包装器
│   ├── ScrapeForm.tsx       # 网页爬虫表单
│   └── KuaishouSigi3.tsx  # 快手 sigi3 参数获取组件
├── lib/                     # 工具库
│   ├── auth.ts              # NextAuth 配置
│   └── prisma.ts            # Prisma 客户端
├── prisma/                  # Prisma 配置
│   └── schema.prisma        # 数据库模型
├── scripts/                 # Python 脚本
│   ├── scraper.py           # 网页爬虫脚本
│   ├── kwaishou_sigi3.py    # 快手 sigi3 计算脚本
│   ├── requirements.txt      # Python 依赖
│   └── README.md           # Python 脚本说明
├── 爬虫进阶/                 # 爬虫学习资料和案例
│   ├── 第一章js逆向/         # JavaScript 逆向工程学习
│   │   ├── 012lessons/      # 快手 sigi3 逆向案例
│   │   │   ├── bundle.js    # 逆向 JS 代码
│   │   │   └── textdemo.py  # Python 实现
│   ├── 第二章自动化爬虫/       # 自动化爬虫案例
│   └── 第三章数据库/          # 数据库操作学习
├── types/                   # TypeScript 类型定义
│   └── next-auth.d.ts       # NextAuth 类型扩展
├── .env.example             # 环境变量示例
├── .gitignore               # Git 忽略文件
├── README.md               # 项目文档
├── next.config.js           # Next.js 配置
├── package.json             # 项目依赖
├── postcss.config.js        # PostCSS 配置
├── sig3_service.py          # FastAPI 服务，用于 sig3 计算
├── tailwind.config.ts       # Tailwind CSS 配置
└── tsconfig.json            # TypeScript 配置
```

## 数据库模型

### User 表
- `id`: 用户唯一标识
- `name`: 用户姓名
- `email`: 邮箱地址（唯一）
- `password`: 加密密码
- `image`: 头像 URL
- `createdAt`: 创建时间
- `updatedAt`: 更新时间

### ApiCallLog 表
- `id`: 日志唯一标识
- `userId`: 关联用户 ID
- `endpoint`: API 端点
- `method`: 请求方法
- `statusCode`: 响应状态码
- `duration`: 请求耗时（毫秒）
- `requestSize`: 请求大小
- `responseSize`: 响应大小
- `createdAt`: 创建时间
- `updatedAt`: 更新时间

## 快速开始

### 1. 环境准备

确保已安装 Node.js 18+ 和 npm/yarn/pnpm，以及 Python 3.7+。

### 2. 安装依赖

```bash
# 安装 Node.js 依赖
npm install

# 安装 Python 依赖
cd scripts
pip install -r requirements.txt

# 安装 FastAPI 依赖
pip install fastapi uvicorn
```

### 3. 配置环境变量

复制 `.env.example` 为 `.env` 并填写配置：

```bash
cp .env.example .env
```

编辑 `.env` 文件：

```env
# Database
DATABASE_URL="postgresql://username:password@ep-xxx.region.aws.neon.tech/neondb?sslmode=require"

# NextAuth
NEXTAUTH_URL="http://localhost:3000"
NEXTAUTH_SECRET="your-secret-key-here"

# App
NODE_ENV="development"
```

**生成 NEXTAUTH_SECRET：**

```bash
openssl rand -base64 32
```

### 4. 配置 Neon 数据库

1. 访问 [Neon Console](https://console.neon.tech/)
2. 创建新项目
3. 获取数据库连接字符串
4. 将连接字符串填入 `.env` 文件的 `DATABASE_URL`

### 5. 初始化数据库

```bash
# 生成 Prisma Client
npm run db:generate

# 推送数据库 schema
npm run db:push
```

### 6. 启动服务

**启动 FastAPI 服务（用于 sig3 计算）：**
```bash
python -m uvicorn sig3_service:app --host 0.0.0.0 --port 8000
```

**启动 Next.js 开发服务器：**
```bash
npm run dev
```

访问 [http://localhost:3000](http://localhost:3000) 查看应用。

## 可用命令

```bash
# 开发模式
npm run dev

# 生产构建
npm run build

# 启动生产服务器
npm start

# 代码检查
npm run lint

# 生成 Prisma Client
npm run db:generate

# 推送数据库 schema
npm run db:push

# 打开 Prisma Studio（数据库可视化工具）
npm run db:studio

# 启动 FastAPI 服务
python -m uvicorn sig3_service:app --host 0.0.0.0 --port 8000

# 测试 FastAPI 服务
curl -X POST http://localhost:8000/get_sig3 -H "Content-Type: application/json" -d '{"url": "https://cp.kuaishou.com/rest/v2/creator/pc/authority/account/current"}'
```

## API 接口

### 认证相关

- `POST /api/auth/register` - 用户注册
- `POST /api/auth/signin` - 用户登录（通过 NextAuth）
- `POST /api/auth/signout` - 用户登出（通过 NextAuth）

### 用户相关

- `GET /api/user` - 获取当前用户信息
- `PATCH /api/user` - 更新用户信息

### API 日志

- `GET /api/logs` - 获取 API 调用日志（分页）
- `POST /api/logs` - 创建 API 调用日志

### 统计数据

- `GET /api/stats` - 获取 API 调用统计数据

### 网页爬虫

- `POST /api/scrape` - 网页内容提取

**请求参数：**
```json
{
  "url": "https://example.com",
  "selector": "h1, p"
}
```

**响应格式：**
```json
{
  "status": "success",
  "data": ["文本1", "文本2"]
}
```

**前端调用示例：**
```javascript
async function scrapeWebsite(url, selector) {
  const response = await fetch("/api/scrape", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ url, selector }),
  });

  const result = await response.json();
  if (result.status === "success") {
    console.log("提取成功:", result.data);
  } else {
    console.error("提取失败:", result.message);
  }
}

// 调用示例
scrapeWebsite("https://example.com", "h1, p");
```

### 快手 sigi3 参数计算

- `POST /api/kwaishou/sig3` - 获取快手网页端 sigi3 参数（新，带智能缓存）
- `POST /api/kwaishou/sigi3` - 获取快手网页端 sigi3 参数（旧，子进程调用）

**请求参数：**
```json
{
  "url": "https://cp.kuaishou.com/rest/v2/creator/pc/authority/account/current" // 可选，默认值为该 URL
}
```

**响应格式：**
```json
{
  "status": "success",
  "__NS_sig3": "计算得到的 sigi3 字符串"
}
```

**智能缓存机制：**
- 缓存有效期：5 分钟
- 预刷新时间：1 分钟（快过期时自动后台刷新）
- 错误重试：同步刷新失败时使用过期缓存
- 响应速度：缓存命中时秒级返回

**前端调用示例：**
```javascript
async function getKuaishouSigi3(url) {
  const response = await fetch("/api/kwaishou/sig3", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ url }), // 可选，不提供则使用默认 URL
  });

  const result = await response.json();
  if (result.status === "success") {
    console.log("sigi3 参数:", result.__NS_sig3);
  } else {
    console.error("获取失败:", result.message);
  }
}

// 调用示例
getKuaishouSigi3(); // 使用默认 URL
getKuaishouSigi3("https://cp.kuaishou.com/rest/v2/creator/pc/authority/account/current"); // 自定义 URL
```

## 功能特性

- ✅ 用户注册和登录
- ✅ 密码加密存储
- ✅ 会话管理
- ✅ API 调用日志记录
- ✅ 数据统计和分析
- ✅ 网页内容提取（爬虫功能）
- ✅ 请求头伪装，防止反爬
- ✅ 完善的异常处理
- ✅ 快手 sigi3 参数计算
- ✅ Python + JavaScript 混合架构
- ✅ FastAPI 常驻服务，提升性能
- ✅ 智能缓存机制，减少重复计算
- ✅ 响应式设计
- ✅ TypeScript 类型安全
- ✅ 现代化 UI 设计
- ✅ 爬虫进阶学习资料
- ✅ 智能缓存 + 预刷新 + 错误重试三重机制
- ✅ 10 秒请求超时保护
- ✅ 灵活的 URL 参数支持
- ✅ 高性能的 JS 环境加载

## Python 脚本说明

项目使用 Python 脚本处理复杂算法和逆向工程：

### 网页爬虫脚本

**scripts/scraper.py**
- 功能：网页内容提取
- 依赖：requests, beautifulsoup4, lxml
- 输入：URL 和 CSS 选择器
- 输出：JSON 格式的提取结果

### 快手 sigi3 计算脚本

**scripts/kwaishou_sigi3.py**
- 功能：快手网页端 sigi3 参数计算（旧版本）
- 依赖：根据实际算法需求添加
- 输入：无（内部逻辑）
- 输出：JSON 格式的 sigi3 参数

**爬虫进阶脚本**

**爬虫进阶/第一章js逆向/012lessons/textdemo.py**
- 功能：快手 sigi3 参数计算（进阶实现）
- 依赖：requests, json, os, subprocess, tempfile
- 输入：无（内部逻辑）
- 输出：计算得到的 sigi3 字符串

**FastAPI 服务**

**sig3_service.py**
- 功能：提供 sig3 计算的 HTTP 服务
- 依赖：fastapi, uvicorn, execjs（隐含依赖）
- 接口：`POST /get_sig3`
- 特点：全局只加载一次 JS 环境，提升性能
- 路径：自动基于脚本绝对路径加载 `爬虫进阶/第一章js逆向/012lessons/bundle.js`

**自定义算法：**
在 `scripts/kwaishou_sigi3.py` 或 `爬虫进阶/第一章js逆向/012lessons/textdemo.py` 中实现你的逆向算法。

### Python 依赖安装

```bash
# 安装基础 Python 依赖
cd scripts
pip install -r requirements.txt

# 安装 FastAPI 依赖
pip install fastapi uvicorn
```

## 爬虫进阶学习资料

项目包含了丰富的爬虫学习资料和案例，位于 `爬虫进阶/` 目录：

### 第一章：JavaScript 逆向工程
- 包含多个 JavaScript 加密算法逆向案例
- 学习如何分析和破解网站的加密参数
- 提供完整的 Python 实现代码

### 第二章：自动化爬虫
- 包含验证码处理、登录自动化等案例
- 学习如何使用 Selenium 等工具实现自动化爬虫
- 提供完整的自动化爬虫示例

### 第三章：数据库操作
- 学习如何使用 SQLite 等数据库存储爬虫数据
- 包含数据库的增删改查操作示例
- 提供完整的数据库操作代码

## 部署

### Vercel 部署

1. 将代码推送到 GitHub
2. 在 Vercel 导入项目
3. 配置环境变量
4. 部署完成

### 环境变量配置

在 Vercel 项目设置中添加以下环境变量：

- `DATABASE_URL`
- `NEXTAUTH_URL`
- `NEXTAUTH_SECRET`

### Python 环境配置

确保服务器已安装 Python 3.7+，并安装所需的依赖包：

```bash
pip install fastapi uvicorn
```

### 服务启动

**生产环境启动命令：**

```bash
# 构建 Next.js 应用
npm run build

# 启动 Next.js 服务
npm start

# 启动 FastAPI 服务（后台运行）
nohup python -m uvicorn sig3_service:app --host 0.0.0.0 --port 8000 > sig3_service.log 2>&1 &
```

**开发环境启动命令：**

```bash
# 启动 FastAPI 服务（新窗口）
python -m uvicorn sig3_service:app --host 0.0.0.0 --port 8000

# 启动 Next.js 开发服务器
npm run dev
```

## 开发指南

### 调试 Python 脚本

```bash
# 测试网页爬虫
cd scripts
python scraper.py "https://example.com" "h1"

# 测试快手 sigi3 计算（旧）
python kwaishou_sigi3.py

# 测试快手 sigi3 计算（新）
cd "爬虫进阶/第一章js逆向/012lessons"
python textdemo.py

# 测试 FastAPI 服务
curl -X POST http://localhost:8000/get_sig3 -H "Content-Type: application/json" -d '{"url": "https://cp.kuaishou.com/rest/v2/creator/pc/authority/account/current"}'
```

### 性能优化

1. **FastAPI 服务**：全局只加载一次 JS 环境，避免重复加载
2. **智能缓存**：Next.js API 实现了 5 分钟缓存，1 分钟预刷新
3. **异步处理**：后台预刷新，用户无感知
4. **错误处理**：完善的异常捕获和友好的错误提示
5. **请求超时保护**：使用 AbortController 实现 10 秒超时，防止服务挂起
6. **缓存降级策略**：同步刷新失败时使用过期缓存，提高可用性
7. **灵活的 URL 参数**：支持自定义目标 URL，适应不同场景
8. **高效的 JS 执行**：FastAPI 服务全局缓存 JS 环境，提升计算速度

### 扩展功能

项目采用模块化架构，易于扩展：

- **新增爬虫目标**：在 `scripts/` 下添加新的爬虫脚本
- **新增算法计算**：在 `scripts/` 下添加新的计算脚本
- **新增 API 接口**：在 `app/api/` 下创建新的路由
- **新增前端组件**：在 `components/` 下添加新的 React 组件
- **新增学习资料**：在 `爬虫进阶/` 目录下添加新的学习案例
- **新增 FastAPI 接口**：在 `sig3_service.py` 中添加新的接口

## 许可证

MIT License
