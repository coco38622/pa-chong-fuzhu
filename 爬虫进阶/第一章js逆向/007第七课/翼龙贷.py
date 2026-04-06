import execjs
import os
import requests

class JSExecutor:
    def __init__(self, js_file_path):
        """
        初始化加载 JS 文件
        :param js_file_path: .js 文件的路径
        """
        if not os.path.exists(js_file_path):
            raise FileNotFoundError(f"JS 文件不存在: {js_file_path}")
        with open(js_file_path, 'r', encoding='utf-8') as f:
            self.js_code = f.read()
            self.ctx = execjs.compile(self.js_code)

    def call(self, func_name, *args):
        """
        调用 JS 中的函数
        :param func_name: 函数名
        :param args: 参数列表
        :return: 执行结果
        """
        return self.ctx.call(func_name, *args)
    

def login_api(password):
    
    cookies = {
        'sid': 'lcqt_713bf225-4d95-4975-9e0b-6b5228869991_1748268092820',
        '__jsluid_s': '62cda4fdbf3dae2cb2c508b50bc27864',
    }

    headers = {
        'Accept': 'application/json, text/plain, */*',
        'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'Connection': 'keep-alive',
        'Content-Type': 'application/x-www-form-urlencoded',
        'Origin': 'https://cj.eloancn.com',
        'Referer': 'https://cj.eloancn.com/user/login?service=https%3A%2F%2Fcj.eloancn.co%E2%80%A6',
        'Sec-Fetch-Dest': 'empty',
        'Sec-Fetch-Mode': 'cors',
        'Sec-Fetch-Site': 'same-origin',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36 Edg/136.0.0.0',
        'sec-ch-ua': '"Chromium";v="136", "Microsoft Edge";v="136", "Not.A/Brand";v="99"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        # 'Cookie': 'sid=lcqt_713bf225-4d95-4975-9e0b-6b5228869991_1748268092820; __jsluid_s=62cda4fdbf3dae2cb2c508b50bc27864',
    }

    data = {
        'version': '0.31105424657720737',
        'platform': '5',
        'username': '13788302728',
        'password': password,
        'service': 'https://cj.eloancn.com/pcgway/app001/v1/02?ret=aHR0cHM6Ly9jai5lbG9hbmNuLmNvbQ==',
    }
    print(data)
    
    response = requests.post('https://cj.eloancn.com/pcgway/login/v1/02', cookies=cookies, headers=headers, data=data)
    print(response.json())
    return response.json()


if __name__ == "__main__":
    print(os.getcwd())
    js_executor = JSExecutor('./第一章js逆向/007第七课/demo.js')
    DESkey = "e9284d45-cf2a-4e46-9367-f122413ca6b0"
    password = "12345678"
    # password = "12345678"//这里实现用户输入密码
    result = js_executor.call('encryptByDES',password, DESkey)
    print(repr(result))
    login_api(result)