# Enterprise Next.js App

企业级标准的 Next.js 全栈应用，使用现代化的技术栈构建。

## 技术栈

- **Next.js 15+** - React 框架，使用 App Router
- **TypeScript** - 类型安全的 JavaScript
- **Tailwind CSS** - 实用优先的 CSS 框架
- **Prisma ORM** - 现代化的数据库 ORM
- **PostgreSQL** - 关系型数据库（使用 Neon 云数据库）
- **NextAuth.js** - Next.js 的身份认证解决方案

## 项目结构

```
.
├── app/                      # Next.js App Router 目录
│   ├── api/                  # API 路由
│   │   ├── auth/            # 认证相关 API
│   │   │   ├── [...nextauth]/route.ts  # NextAuth 路由
│   │   │   └── register/route.ts      # 注册 API
│   │   ├── logs/            # API 日志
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
│   └── Pricing.tsx          # 定价卡片
├── lib/                     # 工具库
│   ├── auth.ts              # NextAuth 配置
│   └── prisma.ts            # Prisma 客户端
├── prisma/                  # Prisma 配置
│   └── schema.prisma        # 数据库模型
├── types/                   # TypeScript 类型定义
│   └── next-auth.d.ts       # NextAuth 类型扩展
├── .env.example             # 环境变量示例
├── .gitignore               # Git 忽略文件
├── next.config.js           # Next.js 配置
├── package.json             # 项目依赖
├── postcss.config.js        # PostCSS 配置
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

确保已安装 Node.js 18+ 和 npm/yarn/pnpm。

### 2. 安装依赖

```bash
npm install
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

### 6. 启动开发服务器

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

## 功能特性

- ✅ 用户注册和登录
- ✅ 密码加密存储
- ✅ 会话管理
- ✅ API 调用日志记录
- ✅ 数据统计和分析
- ✅ 响应式设计
- ✅ TypeScript 类型安全
- ✅ 现代化 UI 设计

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

## 许可证

MIT License
