import execjs
import os
import base64
import json
import requests

class JSExecutor:
    def __init__(self, js_file_path):
        """
        初始化加载JS文件
        :param js_file_path: .js 文件的路径
        """
        if not os.path.exists(js_file_path):
            raise FileNotFoundError(f"JS 文件不存在: {js_file_path}")
        
        with open(js_file_path, 'r', encoding='utf-8') as f:
            self.js_code = f.read()
        
        self.ctx = execjs.compile(self.js_code)

    def call(self, func_name, *args):
        """
        调用JS中的函数
        :param func_name: 函数名
        :param args: 参数列表
        :return: 执行结果
        """
        return self.ctx.call(func_name, *args)
 
def get_data(param):

    headers = {
        'Accept': '*/*',
        'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'Connection': 'keep-alive',
        'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8',
        'Origin': 'https://www.zq12369.com',
        'Referer': 'https://www.zq12369.com/environment.php?order=desc&tab=rank',
        'Sec-Fetch-Dest': 'empty',
        'Sec-Fetch-Mode': 'cors',
        'Sec-Fetch-Site': 'same-origin',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36 Edg/136.0.0.0',
        'X-Requested-With': 'XMLHttpRequest',
        'sec-ch-ua': '"Chromium";v="136", "Microsoft Edge";v="136", "Not.A/Brand";v="99"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
    }

    data = {
        'param': param
    }

    response = requests.post('https://www.zq12369.com/api/newzhenqiapi.php', headers=headers, data=data)
    print(response.text)
    return response.text

    
if __name__ == "__main__":
    js_executor = JSExecutor(r"f:\爬虫进阶\第一章js逆向\008第八课\getParam.js")
    param = js_executor.call("getParam", 'GETCITYAQIRANK', '{}')
    print(param)  
    # print('=====================================================================')
    data = get_data(param)
    res = js_executor.call("decryptData", data)
    print(res)
    decode = base64.b64decode(res)
    # print(decode)
    # print('='*30)
    decoded_str = decoded_data = json.loads(decode)
    # print(decoded_str)
    
    # print('='*30)
    result = decoded_str['result']
    # print(result)
    # print('='*50)
    data = result['data']
    print(data)
    # print('='*50)
    rows = data['rows']
    # print(rows)
    # print('='*50)
    # print(rows[0])
    for row in rows:
        cityname =  row['cityname']
        print(cityname)