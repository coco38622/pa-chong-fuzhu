import json
import os
import subprocess
import tempfile
import sys
import re

class JSExecutor:
    def __init__(self, js_file_path):
        if not os.path.exists(js_file_path):
            raise FileNotFoundError(f"JS 文件不存在: {js_file_path}")

        with open(js_file_path, "r", encoding="utf-8") as f:
            self.js_code = f.read()

    def call(self, func_name, *args):
        with tempfile.NamedTemporaryFile(mode='w', suffix='.js', delete=False, encoding='utf-8') as f:
            f.write(self.js_code)
            f.write('\n')
            args_str = ','.join([json.dumps(arg, ensure_ascii=False) for arg in args])
            f.write(f'console.log({func_name}({args_str}));')
            temp_file = f.name
        
        try:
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
            if os.path.exists(temp_file):
                os.unlink(temp_file)

def extract_sig3(text):
    """
    用正则表达式从文本中提取最后一个 __NS_sig3= 后的纯十六进制加密串
    """
    # 匹配 __NS_sig3= 后的十六进制字符串（0-9, a-f, A-F）
    matches = re.findall(r'__NS_sig3=([0-9a-fA-F]+)', text)
    if matches:
        # 返回最后一个匹配的结果（确保是最新的）
        return matches[-1]
    return None

def main():
    try:
        if len(sys.argv) > 1:
            params = json.loads(sys.argv[1])
            url = params.get('url', '')
        else:
            url = ''
        
        script_dir = os.path.dirname(os.path.abspath(__file__))
        bundle_js_path = os.path.join(script_dir, 'bundle.js')
        
        js_executor = JSExecutor(bundle_js_path)
        result = js_executor.call('EncSig3', url)
        
        # 提取纯十六进制加密串
        sig3 = extract_sig3(result)
        
        if sig3:
            output = {
                "status": "success",
                "__NS_sig3": sig3
            }
        else:
            output = {
                "status": "error",
                "__NS_sig3": None,
                "message": "未能提取到 __NS_sig3 值"
            }
        
        print(json.dumps(output, ensure_ascii=False))
        
    except FileNotFoundError as e:
        output = {
            "status": "error",
            "__NS_sig3": None,
            "message": str(e)
        }
        print(json.dumps(output, ensure_ascii=False))
    except Exception as e:
        output = {
            "status": "error",
            "__NS_sig3": None,
            "message": f"sigi3 计算失败: {str(e)}"
        }
        print(json.dumps(output, ensure_ascii=False))

if __name__ == '__main__':
    main()
