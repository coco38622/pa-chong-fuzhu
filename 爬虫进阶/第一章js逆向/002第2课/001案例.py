import requests
import hashlib
import time
import json

def get_clienttime():
    return int(time.time() * 1000)


def enc_sign(keyword, clienttime):
    data = f"NVPh5oo715z5DIWAeQlhMDsWXXQV4hwtappid=1014bitrate=0callback=callback123clienttime={str(clienttime)}clientver=1000dfid=1bmJja3EGUvS2M761P0rJyFcfilter=10inputtype=0iscorrection=1isfuzzy=0keyword={str(keyword)}mid=edf25d55374f2bddecb22b024076d17apage=1pagesize=30platform=WebFilterprivilege_filter=0srcappid=2919token=userid=0uuid=edf25d55374f2bddecb22b024076d17aNVPh5oo715z5DIWAeQlhMDsWXXQV4hwt"
    return hashlib.md5(data.encode("utf-8")).hexdigest()


def api_song(keyword):
    clienttime = str(get_clienttime())
    signature = enc_sign(keyword, clienttime)

    cookies = {
        "kg_mid": "edf25d55374f2bddecb22b024076d17a",
        "kg_dfid": "1bmJja3EGUvS2M761P0rJyFc",
        "kg_open_key": "7eabe5a25867987489e674e0b8a8f770",
        "kg_mid_temp": "edf25d55374f2bddecb22b024076d17a",
        "kg_dfid_collect": "d41d8cd98f00b204e9800998ecf8427e",
        "Hm_lvt_aedee6983d4cfc62f509129360d6bb3d": "1747315714,1747396696,1747475179",
        "HMACCOUNT": "B03FBF9329286F91",
        "Hm_lpvt_aedee6983d4cfc62f509129360d6bb3d": "1747475276",
    }

    headers = {
        "accept": "*/*",
        "accept-language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6",
        "referer": "https://www.kugou.com/",
        "sec-ch-ua": '"Chromium";v="136", "Microsoft Edge";v="136", "Not.A/Brand";v="99"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Windows"',
        "sec-fetch-dest": "script",
        "sec-fetch-mode": "no-cors",
        "sec-fetch-site": "same-site",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36 Edg/136.0.0.0",
        # 'cookie': 'kg_mid=edf25d55374f2bddecb22b024076d17a; kg_dfid=1bmJja3EGUvS2M761P0rJyFc; kg_open_key=7eabe5a25867987489e674e0b8a8f770; kg_mid_temp=edf25d55374f2bddecb22b024076d17a; kg_dfid_collect=d41d8cd98f00b204e9800998ecf8427e; Hm_lvt_aedee6983d4cfc62f509129360d6bb3d=1747315714,1747396696,1747475179; HMACCOUNT=B03FBF9329286F91; Hm_lpvt_aedee6983d4cfc62f509129360d6bb3d=1747475276',
    }

    params = {
        "callback": "callback123",
        "srcappid": "2919",
        "clientver": "1000",
        "clienttime": clienttime,
        "mid": "edf25d55374f2bddecb22b024076d17a",
        "uuid": "edf25d55374f2bddecb22b024076d17a",
        "dfid": "1bmJja3EGUvS2M761P0rJyFc",
        "keyword": keyword,
        "page": "1",
        "pagesize": "30",
        "bitrate": "0",
        "isfuzzy": "0",
        "inputtype": "0",
        "platform": "WebFilter",
        "userid": "0",
        "iscorrection": "1",
        "privilege_filter": "0",
        "filter": "10",
        "token": "",
        "appid": "1014",
        "signature": signature,
    }

    response = requests.get(
        "https://complexsearch.kugou.com/v2/search/song",
        params=params,
        cookies=cookies,
        headers=headers,
    )
    # print(response.text)
    result = response.text[len("callback123(") : -2]
    # print(result)
    JSONOBJ = json.loads(result)

    lists = JSONOBJ["data"]["lists"]
    for list in lists:
        FileName = list["FileName"]
        print(FileName)

api_song("无名的人")
api_song("无名之辈")
api_song("唯一")
api_song("你知道的越多")

# cookies = {
#     'kg_mid': 'f8cf25a705cb2ba822665446773d069b',
#     'kg_dfid': '2mRrF62z4xYA1KWtmR1QhgzL',
#     'cx-std-params': 'XFCa2ZkPWY4Y2YyNWE3MDVjYjJiYTgyMjY2NTQ0Njc3M2QwNjliJnNzYWQ9ZjhjZjI1YTcwNWNiMmJhODIyNjY1NDQ2NzczZDA2OWImZGZpZD0ybVJyRjYyejR4WUExS1d0bVIxUWhnekwmc3RkX3BsYXQ9Nw%3D%3D',
#     'kg_mid_temp': 'f8cf25a705cb2ba822665446773d069b',
#     'kg_dfid_collect': 'd41d8cd98f00b204e9800998ecf8427e',
#     'Hm_lvt_aedee6983d4cfc62f509129360d6bb3d': '1747224307',
#     'HMACCOUNT': '5205044AE72D201F',
#     'Hm_lpvt_aedee6983d4cfc62f509129360d6bb3d': '1747224670',
# }

# headers = {
#     'accept': '*/*',
#     'accept-language': 'zh,zh-CN;q=0.9',
#     'cache-control': 'no-cache',
#     'pragma': 'no-cache',
#     'referer': 'https://www.kugou.com/',
#     'sec-ch-ua': '"Chromium";v="136", "Google Chrome";v="136", "Not.A/Brand";v="99"',
#     'sec-ch-ua-mobile': '?0',
#     'sec-ch-ua-platform': '"Windows"',
#     'sec-fetch-dest': 'script',
#     'sec-fetch-mode': 'no-cors',
#     'sec-fetch-site': 'same-site',
#     'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36',
#     # 'cookie': 'kg_mid=f8cf25a705cb2ba822665446773d069b; kg_dfid=2mRrF62z4xYA1KWtmR1QhgzL; cx-std-params=XFCa2ZkPWY4Y2YyNWE3MDVjYjJiYTgyMjY2NTQ0Njc3M2QwNjliJnNzYWQ9ZjhjZjI1YTcwNWNiMmJhODIyNjY1NDQ2NzczZDA2OWImZGZpZD0ybVJyRjYyejR4WUExS1d0bVIxUWhnekwmc3RkX3BsYXQ9Nw%3D%3D; kg_mid_temp=f8cf25a705cb2ba822665446773d069b; kg_dfid_collect=d41d8cd98f00b204e9800998ecf8427e; Hm_lvt_aedee6983d4cfc62f509129360d6bb3d=1747224307; HMACCOUNT=5205044AE72D201F; Hm_lpvt_aedee6983d4cfc62f509129360d6bb3d=1747224670',
# }

# params = {
#     'callback': 'callback123',
#     'srcappid': '2919',
#     'clientver': '1000',
#     'clienttime': '1747224670470',
#     'mid': 'f8cf25a705cb2ba822665446773d069b',
#     'uuid': 'f8cf25a705cb2ba822665446773d069b',
#     'dfid': '2mRrF62z4xYA1KWtmR1QhgzL',
#     'keyword': '无名的人',
#     'page': '1',
#     'pagesize': '30',
#     'bitrate': '0',
#     'isfuzzy': '0',
#     'inputtype': '0',
#     'platform': 'WebFilter',
#     'userid': '0',
#     'iscorrection': '1',
#     'privilege_filter': '0',
#     'filter': '10',
#     'token': '',
#     'appid': '1014',
#     'signature': 'b0dbfa262163b2a6ebc1f4037681f146',
# }

# response = requests.get('https://complexsearch.kugou.com/v2/search/song', params=params, cookies=cookies, headers=headers)
# # print(response.text)
# result = response.text[len('callback123('):-2]
# print(result)
# JSONOBJ = json.loads(result)

# lists = JSONOBJ['data']['lists']
# for list in lists:
#     FileName = list['FileName']
#     print(FileName)
