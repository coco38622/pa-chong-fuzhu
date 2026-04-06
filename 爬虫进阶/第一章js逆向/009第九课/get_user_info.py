import hashlib
import execjs
import os
import requests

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

        self.ctx = execjs.compile(self.js_code)

    def call(self, func_name, *args):
        """
        调用JS中的函数
        :param func_name: 函数名
        :param args: 参数列表
        :return: 执行结果
        """
        return self.ctx.call(func_name, *args)


def getSig(payload):
    # 创建一个 MD5 哈希对象
    hash_object = hashlib.md5()
    _p = "W5D80NFZHAYB8EUI2T649RT2MNRMVE2O"
    # 使用 UTF-8 编码将输入字符串更新到哈希对象中
    hash_object.update((payload + _p).encode("utf-8"))

    # 返回十六进制格式的哈希值
    return hash_object.hexdigest().upper()

def get_Api(payload,sig):
    cookies = {
        'btoken': 'NYQXY8YXOIGHK0E8PH9STFLAZ03379E7',
        'Hm_lvt_42317524c1662a500d12d3784dbea0f8': '1748932093,1748934449',
        'HMACCOUNT': 'B03FBF9329286F91',
        'Hm_lpvt_42317524c1662a500d12d3784dbea0f8': '1748934507',
    }

    headers = {
        'accept': 'application/json',
        'accept-language': 'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'content-type': 'application/json',
        'origin': 'https://www.xiniudata.com',
        'priority': 'u=1, i',
        'referer': 'https://www.xiniudata.com/industry/newest?from=data',
        'sec-ch-ua': '"Chromium";v="136", "Microsoft Edge";v="136", "Not.A/Brand";v="99"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-origin',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36 Edg/136.0.0.0',
        # 'cookie': 'btoken=NYQXY8YXOIGHK0E8PH9STFLAZ03379E7; Hm_lvt_42317524c1662a500d12d3784dbea0f8=1748932093,1748934449; HMACCOUNT=B03FBF9329286F91; Hm_lpvt_42317524c1662a500d12d3784dbea0f8=1748934507',
    }

    json_data = {
        'payload':payload,
        'sig':sig,
        'v': 1,
    }

    response = requests.post(
        'https://www.xiniudata.com/api2/service/x_service/person_user/get_user_info',
        cookies=cookies,
        headers=headers,
        json=json_data,
    )

# Note: json_data will not be serialized by requests
# exactly as it was in the original request.
#data = '{"payload":"LEg=","sig":"4DA6328ED82E464C7C1A9735C490F9E0","v":1}'
#response = requests.post(
#    'https://www.xiniudata.com/api2/service/x_service/person_user/get_user_info',
#    cookies=cookies,
#    headers=headers,
#    data=data,
#)
    print(response.json()['d'])
    return response.json()['d']

# ====================================================================================
# ... existing class definitions ...

if __name__ == "__main__":
    try:
        # 初始化JS执行器（需要替换实际js文件路径）
        js_executor = JSExecutor("./第一章js逆向/009第九课/get_user_info.js")

        # 调用JS中的函数示例（假设js文件中有个add函数）
        # e = '{}'
        e = '{"sort":1,"start":0,"limit":20}'
        Payload = js_executor.call("getPayload",e)
        print(Payload)

    except FileNotFoundError as e:
        print(f"文件错误: {e}")
    except Exception as e:
        print(f"执行出错: {e}")
    sig = getSig(Payload)
    print(sig)
    data = get_Api(Payload,sig)
    print(data)