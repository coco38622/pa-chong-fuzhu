from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import os
import re
import subprocess
import tempfile
import json

app = FastAPI()

# 配置 CORS，允许 Next.js 应用访问
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 在生产环境中应该设置具体的域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 全局变量，用于存储 JS 执行环境
js_executor = None

class JSExecutor:
    def __init__(self, js_file_path):
        """
        初始化加载JS文件
        :param js_file_path: .js 文件的路径
        """
        if not os.path.exists(js_file_path):
            raise FileNotFoundError(f"JS 文件不存在: {js_file_path}")

        with open(js_file_path, "r", encoding="utf-8") as f:
            self.js_code = f.read()

    def call(self, func_name, *args):
        """
        调用JS中的函数
        :param func_name: 函数名
        :param args: 参数列表
        :return: 执行结果
        """
        # 创建临时JS文件，包含调用代码
        with tempfile.NamedTemporaryFile(mode='w', suffix='.js', delete=False, encoding='utf-8') as f:
            # 写入原始JS代码
            f.write(self.js_code)
            f.write('\n')
            # 写入调用代码
            args_str = ','.join([json.dumps(arg, ensure_ascii=False) for arg in args])
            f.write(f'console.log({func_name}({args_str}));')
            temp_file = f.name
        
        try:
            # 使用subprocess执行Node.js，确保使用UTF-8编码
            result = subprocess.run(
                ['node', temp_file],
                capture_output=True,
                text=True,
                encoding='utf-8',
                env={**os.environ, 'NODE_ENV': 'production'}
            )
            if result.returncode != 0:
                raise Exception(f"JavaScript执行错误: {result.stderr}")
            return result.stdout.strip()
        finally:
            # 清理临时文件
            if os.path.exists(temp_file):
                os.unlink(temp_file)

def extract_sig3(text):
    """
    用正则表达式从文本中提取最后一个 __NS_sig3= 后的纯十六进制加密串
    """
    # 匹配 __NS_sig3= 后的十六进制字符串（0-9, a-f, A-F）
    matches = re.findall(r'__NS_sig3=([a-f0-9]+)', text, re.IGNORECASE)
    if matches:
        # 返回最后一个匹配的结果（确保是最新的）
        return matches[-1]
    return None

# 应用启动时初始化 JS 执行环境
@app.on_event("startup")
async def startup_event():
    global js_executor
    try:
        # 构建 bundle.js 的路径（相对路径）
        script_dir = os.path.dirname(os.path.abspath(__file__))
        bundle_js_path = os.path.join(script_dir, '爬虫进阶', '第一章js逆向', '012lessons', 'bundle.js')
        
        # 初始化 JS 执行器
        js_executor = JSExecutor(bundle_js_path)
        print(f"✅ JS 执行环境初始化成功，bundle.js 路径: {bundle_js_path}")
    except Exception as e:
        print(f"❌ JS 执行环境初始化失败: {e}")
        js_executor = None

# 提供 GET 请求测试
@app.get("/")
async def root():
    if js_executor:
        return {"status": "success", "message": "Sig3 服务已就绪"}
    else:
        return {"status": "error", "message": "JS 执行环境初始化失败"}

# 提供 POST 接口获取 sig3
@app.post("/get_sig3")
async def get_sig3(data: dict):
    """
    获取 sig3 参数
    - **url**: 目标 URL（可选）
    """
    try:
        # 检查 JS 执行环境是否就绪
        if not js_executor:
            raise HTTPException(status_code=503, detail="JS 执行环境未就绪")
        
        # 获取 url 参数
        url = data.get('url', '')
        
        # 调用 JS 函数计算 sig3
        result = js_executor.call('EncSig3', url)
        
        # 提取纯十六进制加密串
        sig3 = extract_sig3(result)
        
        if sig3:
            return {
                "status": "success",
                "__NS_sig3": sig3
            }
        else:
            raise HTTPException(status_code=404, detail="未能提取到 __NS_sig3 值")
            
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"sigi3 计算失败: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
