# Python 爬虫集成说明

## 项目架构

本项目采用 Next.js + Python 混合架构：

```
前端表单 → Next.js API → Python 脚本 → 返回数据给前端
```

## 文件结构

```
├── app/api/scrape/route.ts    # Next.js API 接口
├── scripts/scraper.py          # Python 爬虫脚本
├── scripts/requirements.txt    # Python 依赖
└── components/ScrapeForm.tsx  # 前端表单组件
```

## 安装 Python 依赖

```bash
cd scripts
pip install -r requirements.txt
```

## Python 脚本说明

`scripts/scraper.py` 是爬虫的核心逻辑文件，你可以根据需要修改爬虫实现：

### 当前功能
- 接收 URL 和 CSS 选择器参数
- 使用 requests 发送 HTTP 请求
- 使用 BeautifulSoup 解析 HTML
- 输出 JSON 格式结果

### 自定义爬虫逻辑

你可以修改 `scrape_website()` 函数来实现自己的爬虫逻辑：

```python
def scrape_website(url, selector):
    # 在这里实现你的爬虫逻辑
    # 必须返回以下格式的字典：
    return {
        "status": "success",  # 或 "error"
        "data": ["结果1", "结果2"],  # 提取的数据列表
        "message": "错误信息"  # 仅在 status 为 error 时需要
    }
```

### 支持的参数

- `url`: 目标网页 URL
- `selector`: CSS 选择器（如：h1, p, .class-name）

### 输出格式

成功时：
```json
{
  "status": "success",
  "data": ["文本1", "文本2"]
}
```

失败时：
```json
{
  "status": "error",
  "data": [],
  "message": "错误描述"
}
```

## Next.js API 接口说明

`app/api/scrape/route.ts` 是 Next.js 后端接口，负责：

1. 接收前端 POST 请求
2. 调用 Python 脚本执行爬虫
3. 解析 Python 脚本输出的 JSON
4. 返回结果给前端

### 接口配置

- **超时时间**: 30 秒
- **缓冲区大小**: 10MB
- **错误处理**: 完善的异常捕获

## 前端使用

前端表单已经集成，使用方式：

1. 访问首页
2. 找到"网页数据提取"表单
3. 输入 URL 和 CSS 选择器
4. 点击"提取数据"按钮
5. 查看提取结果

## 开发调试

### 测试 Python 脚本

```bash
cd scripts
python scraper.py "https://example.com" "h1"
```

### 测试 Next.js API

```bash
curl -X POST http://localhost:3000/api/scrape \
  -H "Content-Type: application/json" \
  -d '{"url":"https://example.com","selector":"h1"}'
```

## 常见问题

### 1. Python 脚本未找到

确保 Python 已安装并添加到系统 PATH：

```bash
python --version
```

### 2. 依赖缺失

安装 Python 依赖：

```bash
pip install -r scripts/requirements.txt
```

### 3. 权限问题

确保 Python 脚本有执行权限：

```bash
chmod +x scripts/scraper.py
```

### 4. 超时问题

如果爬取大页面导致超时，可以在 `app/api/scrape/route.ts` 中调整超时时间：

```typescript
const { stdout, stderr } = await execAsync(command, {
  timeout: 60000, // 改为 60 秒
  maxBuffer: 1024 * 1024 * 10,
})
```

## 扩展功能

### 添加更多爬虫参数

修改 Python 脚本接收更多参数：

```python
def main():
    if len(sys.argv) != 4:
        print(json.dumps({
            "status": "error",
            "data": [],
            "message": "参数错误：需要 url、selector 和 method 三个参数"
        }))
        sys.exit(1)
    
    url = sys.argv[1]
    selector = sys.argv[2]
    method = sys.argv[3]  # 新增参数
    
    result = scrape_website(url, selector, method)
    print(json.dumps(result, ensure_ascii=False))
```

### 支持多种爬虫模式

在 Python 脚本中添加不同的爬虫方法：

```python
def scrape_with_selenium(url, selector):
    # 使用 Selenium 爬取动态内容
    pass

def scrape_with_playwright(url, selector):
    # 使用 Playwright 爬取动态内容
    pass

def scrape_website(url, selector, method="requests"):
    if method == "selenium":
        return scrape_with_selenium(url, selector)
    elif method == "playwright":
        return scrape_with_playwright(url, selector)
    else:
        return scrape_with_requests(url, selector)
```

## 安全注意事项

1. **输入验证**: 在 Python 脚本中验证 URL 和选择器的合法性
2. **请求限制**: 添加请求频率限制，避免被封禁
3. **错误处理**: 完善的异常处理，避免脚本崩溃
4. **日志记录**: 添加日志记录，便于调试和监控

## 性能优化

1. **并发请求**: 使用异步请求提高爬取效率
2. **缓存机制**: 对重复请求进行缓存
3. **连接池**: 使用连接池减少连接开销
4. **超时设置**: 合理设置超时时间，避免长时间等待
