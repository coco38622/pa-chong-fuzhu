import requests

cookies = {
    'NMTID': '00OM_jIHnJrzkBQqExsoQniC8S6acsAAAGW_fsXIg',
    'JSESSIONID-WYYY': 'zf7lyuRhW83nWbtqXM52yOTXYhpuBuZz9xk4T86EFwx6hRl0GruDeFVZm9Jmc%2BaCEy4ySqhhR%2B7CH7WB%2FZbJBRUHNEZi3uiGChBboC4iD7ihaxEsrZZDc%2Fj2%2BdrQs3jkH7OBD1yAc9yqgWms6g3Kv8Tlc4pxsfzgba03jKxrKj6U0qYR%3A1748019614387',
    '_iuqxldmzr_': '32',
    '_ntes_nnid': '3544d467e62746c40d8a90f4d7a6338d,1748017814412',
    '_ntes_nuid': '3544d467e62746c40d8a90f4d7a6338d',
    'WEVNSM': '1.0.0',
    'WNMCID': 'zufvqc.1748017816614.01.0',
    'WM_NI': 'D8Bx%2B%2BXBbaRsnfHhBrjVW7jlPZJhhqxASbQg9QtdxL9sFIfjaSvE9PAutum1kYH9kV3CdsoBL9LD%2BAEhAUYOHk7nTGV0dpx0ZxeilLPpWv9w1jTKCTzgYw%2F6F64eYS5EN0M%3D',
    'WM_NIKE': '9ca17ae2e6ffcda170e2e6ee84ea3c91ada4add47f8f9a8ba7d55f968f8eb0d66ea3f1fdccee33a1bbfdafce2af0fea7c3b92a88e88e99aa219c9eae82d179aeba8889c17aaa8a99d8e96894868689eb7bbc9f9d83d46dfb8fbc85fb48fbad8aaae562a38dbaa6bc5c83abbc96f03ba98788daea5ef19dac94ee4a90e784a5aa4b87b88fb6dc458cb5f98fd74d96f0ac91fb3c9aa8ab8aef4894b09997bc7df3b69cacc260bab99798ae3e86eafc86dc59f79b82d1d037e2a3',
    'WM_TID': 'v2RRyVOSvRtBEFVVBRfTaLryrt9IKmYL',
    'sDeviceId': 'YD-bXKj7bAvuOlEAgFRBVeCeL7n7soJwdEx',
    'ntes_utid': 'tid._.8gUDVJ3bQwdEEwEQFQaCPL7mrpoIwLb6._.0',
    '__snaker__id': 'TJ3UiawoHCvSgpYn',
    'gdxidpyhxdE': 'QJt9ivDy9MOoto3QQzgVPKwE2%2Bi1K5RE%5CP4e5WD1%2FZAOXGQLkkLOi8AZiNNK4iLw%2BJAV15vskthvKVO2Zinc7vAzTLu6XjQA8fkui5XqLtafJhNTaYiba4g6ocgI49SBgHhqSRlfxIZ%2F9wUDUmBobK58gjJ4YiKAIv8gVRUXvOJJG3hE%3A1748019063374',
}

headers = {
    'accept': '*/*',
    'accept-language': 'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
    'content-type': 'application/x-www-form-urlencoded',
    'nm-gcore-status': '1',
    'origin': 'https://music.163.com',
    'priority': 'u=1, i',
    'referer': 'https://music.163.com/playlist?id=577991289',
    'sec-ch-ua': '"Chromium";v="136", "Microsoft Edge";v="136", "Not.A/Brand";v="99"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36 Edg/136.0.0.0',
    # 'cookie': 'NMTID=00OM_jIHnJrzkBQqExsoQniC8S6acsAAAGW_fsXIg; JSESSIONID-WYYY=zf7lyuRhW83nWbtqXM52yOTXYhpuBuZz9xk4T86EFwx6hRl0GruDeFVZm9Jmc%2BaCEy4ySqhhR%2B7CH7WB%2FZbJBRUHNEZi3uiGChBboC4iD7ihaxEsrZZDc%2Fj2%2BdrQs3jkH7OBD1yAc9yqgWms6g3Kv8Tlc4pxsfzgba03jKxrKj6U0qYR%3A1748019614387; _iuqxldmzr_=32; _ntes_nnid=3544d467e62746c40d8a90f4d7a6338d,1748017814412; _ntes_nuid=3544d467e62746c40d8a90f4d7a6338d; WEVNSM=1.0.0; WNMCID=zufvqc.1748017816614.01.0; WM_NI=D8Bx%2B%2BXBbaRsnfHhBrjVW7jlPZJhhqxASbQg9QtdxL9sFIfjaSvE9PAutum1kYH9kV3CdsoBL9LD%2BAEhAUYOHk7nTGV0dpx0ZxeilLPpWv9w1jTKCTzgYw%2F6F64eYS5EN0M%3D; WM_NIKE=9ca17ae2e6ffcda170e2e6ee84ea3c91ada4add47f8f9a8ba7d55f968f8eb0d66ea3f1fdccee33a1bbfdafce2af0fea7c3b92a88e88e99aa219c9eae82d179aeba8889c17aaa8a99d8e96894868689eb7bbc9f9d83d46dfb8fbc85fb48fbad8aaae562a38dbaa6bc5c83abbc96f03ba98788daea5ef19dac94ee4a90e784a5aa4b87b88fb6dc458cb5f98fd74d96f0ac91fb3c9aa8ab8aef4894b09997bc7df3b69cacc260bab99798ae3e86eafc86dc59f79b82d1d037e2a3; WM_TID=v2RRyVOSvRtBEFVVBRfTaLryrt9IKmYL; sDeviceId=YD-bXKj7bAvuOlEAgFRBVeCeL7n7soJwdEx; ntes_utid=tid._.8gUDVJ3bQwdEEwEQFQaCPL7mrpoIwLb6._.0; __snaker__id=TJ3UiawoHCvSgpYn; gdxidpyhxdE=QJt9ivDy9MOoto3QQzgVPKwE2%2Bi1K5RE%5CP4e5WD1%2FZAOXGQLkkLOi8AZiNNK4iLw%2BJAV15vskthvKVO2Zinc7vAzTLu6XjQA8fkui5XqLtafJhNTaYiba4g6ocgI49SBgHhqSRlfxIZ%2F9wUDUmBobK58gjJ4YiKAIv8gVRUXvOJJG3hE%3A1748019063374',
}

params = {
    'csrf_token': '',
}

data = {
    'params': '8Y9acnaQDQ5QIWUI4uVlksnOobWgMTUZrVdadWnOQU4EqDUrII3CHK6cCm0y3VOSy4iZCqdMemArrw7dyDyr1Rpsm2prPh279R8zkiXplP6/Uvmbz0L4tkyk27AsanwVl89AGGfg3x36Us6OoaBsNk9EHUfkOkmJJbUEPTk+R5Feoy86kObJoRXDN8iD48ye4Bue90KXV/OpCKuwh/84YaW3TPNiPagbt3aNxVPDEqIerF/aohdEWriendNePCE/pKNX1HvTbbixupYyERLQ0/J9WS9r3qTJF5l7M2DTVPw=',
    'encSecKey': '3558aa54151aaff6a6b109ae60c021588dad502927cab323b964dce0232f856bd875c2f2a587d870d58d9bf2d6b391964029b9951bb86712712dcdfa9d73133226a4b2633886b6d8f1e5a50b4ec563b5f359143f4d8c6b7cbf0ea8207c9c733c1f3155cf87db8a613468dd0ce1474277f7109d3ef72425e38cc13fc366e5fc68',
}
response = requests.post(
    'https://music.163.com/weapi/comment/resource/comments/get',
    params=params,
    cookies=cookies,
    headers=headers,
    data=data,
)
# print(response.text)
JSONBJ = response.json()
cursor = JSONBJ['data']['cursor']
# print(cursor)
comments = JSONBJ['data']['comments']
for comment in comments:
    comment_text =comment['content'] 
    print(comment_text)