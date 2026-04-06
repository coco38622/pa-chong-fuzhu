import requests
import json
import hashlib
import time

def get_sign(data):
    return hashlib.md5(data.encode("utf-8")).hexdigest()

def get_timestamp():
    return str(int(time.time()))

def api_search(word):
    timestamp = get_timestamp()
    # 
    data_sign = f'appid=16073360&pageSize=20&timestamp={timestamp}&type=1&word={word}'
    # 添加服务器要求的签名密钥（根据错误信息逆向推断）
    data_sign += '0b50b02fd0d73a9c4c8c3a781c30845f'  # 这个密钥原被错误拼接在word参数后
    sign = get_sign(data_sign)
    cookies = {
        'Hm_lvt_d0ad46e4afeacf34cd12de4c9b553aa6': '1747744926,1747755730',
        'HMACCOUNT': 'B03FBF9329286F91',
        'Hm_lpvt_d0ad46e4afeacf34cd12de4c9b553aa6': '1747755869',
    }

    headers = {
        'accept': 'application/json, text/plain, */*',
        'accept-language': 'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
        'device-id': '8369da3c75ccd12bc017791df73a85c8',
        'from': 'web',
        'priority': 'u=1, i',
        'referer': 'https://music.91q.com/search?word=%E6%97%A0%E5%90%8D%E7%9A%84%E4%BA%BA',
        'requestid': '1747755938_KjmCZr7',
        'sec-ch-ua': '"Chromium";v="136", "Microsoft Edge";v="136", "Not.A/Brand";v="99"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-origin',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36 Edg/136.0.0.0',
        # 'cookie': 'Hm_lvt_d0ad46e4afeacf34cd12de4c9b553aa6=1747744926,1747755730; HMACCOUNT=B03FBF9329286F91; Hm_lpvt_d0ad46e4afeacf34cd12de4c9b553aa6=1747755869',
    }

    params = {
        'sign': sign,
        'word': word,
        'type': '1',
        'pageSize': '20',
        'appid': '16073360',
        'timestamp': timestamp,
    }

    response = requests.get('https://music.91q.com/v1/search', params=params, cookies=cookies, headers=headers)
    # print(response.text)
    # print(response.json())
    result = response.json()['data']['typeTrack']
    for item in result:
        print(item['artist'][0]['name'])
        
if __name__ == '__main__':
    api_search('唯一')