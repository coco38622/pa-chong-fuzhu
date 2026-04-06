import requests
import json
import os
import execjs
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

url = 'https://cp.kuaishou.com/rest/v2/creator/pc/authority/account/current'

headers = {
  "Accept": "application/json",
  "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6",
  "Connection": "keep-alive",
  "Content-Type": "application/json;charset=UTF-8",
  "Origin": "https://cp.kuaishou.com",
  "Referer": "https://cp.kuaishou.com/profile",
  "Sec-Fetch-Dest": "empty",
  "Sec-Fetch-Mode": "cors",
  "Sec-Fetch-Site": "same-origin",
  "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36 Edg/137.0.0.0",
  "returnSetRootDomainLoginUrl": "true",
  "sec-ch-ua-mobile": "?0",
  "Cookie": "did=web_8d1725932f278f0832114dabbbb834dc; userId=601408767; bUserId=1000465375348; kuaishou.web.cp.api_st=ChZrdWFpc2hvdS53ZWIuY3AuYXBpLnN0ErABsmF5EnV9iYHmZLcZTFAhldEwpnEuuwloeEuUzxFnppWheXrdWWP0i4URExlCQ2IN0aN7J7zMHHao1ubSIr2Gvq8aAAdQXOfTPNbKuFG8wAGDt5Xc_zl7hwoF6-vlqilCdQibrumeiYOlxA9lVxaY-3ASRkvymFRHIzqieOJfncXUFH8q5p_SuocdtpWr0LhqTziWT-IYL9_Sg7JM4zfkgW8RWYLckybc0uxEuxvfCOwaEmyq_OYDEGWlx5BhBFmCK8sWsSIg18z2_rVdor4t-_VfqNMAiK_nct0g7lqb_2HXjH8rU0coBTAB; kuaishou.web.cp.api_ph=b1ccc825367abb7089e63c15e00791b8c9b2"
}

data={
  "kuaishou.web.cp.api_ph": "b1ccc825367abb7089e63c15e00791b8c9b2"
}
data = json.dumps(data, separators=(',', ':'))
params={
  "__NS_sig3": "5c4c0b3b43515f676401020304a26a7cd93d95791d1d1f1f10111208"
}


# 发送GET请求
response = requests.post(url, headers=headers, data=data, params=params)

# print(response.text)
print(response.json())

if __name__ == '__main__':
    try: 
        js_executor = JSExecutor('./第一章js逆向/012lessons/ex.js')
        result = js_executor.call('EncSig3')
        print(result)
    except Exception as e:
        print(e)