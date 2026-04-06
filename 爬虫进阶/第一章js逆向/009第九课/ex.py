import requests

cookies = {
    'btoken': 'NYQXY8YXOIGHK0E8PH9STFLAZ03379E7',
    'Hm_lvt_42317524c1662a500d12d3784dbea0f8': '1749057449,1749103047,1749129706,1749204678',
    'HMACCOUNT': 'B03FBF9329286F91',
    'Hm_lpvt_42317524c1662a500d12d3784dbea0f8': '1749207090',
}

headers = {
    'accept': 'application/json',
    'accept-language': 'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
    'content-type': 'application/json',
    'origin': 'https://www.xiniudata.com',
    'priority': 'u=1, i',
    'referer': 'https://www.xiniudata.com/industry/hot',
    'sec-ch-ua': '"Microsoft Edge";v="137", "Chromium";v="137", "Not/A)Brand";v="24"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36 Edg/137.0.0.0',
    # 'cookie': 'btoken=NYQXY8YXOIGHK0E8PH9STFLAZ03379E7; Hm_lvt_42317524c1662a500d12d3784dbea0f8=1749057449,1749103047,1749129706,1749204678; HMACCOUNT=B03FBF9329286F91; Hm_lpvt_42317524c1662a500d12d3784dbea0f8=1749207090',
}

json_data = {
    'payload': 'LBcrSlQrNHhyYzUjTCAmPRB4FFhQPz1Gb3RqMA==',
    'sig': '2F0EC8C063820A5D6F27EE552637738D',
    'v': 1,
}

response = requests.post(
    'https://www.xiniudata.com/industry/hot',
    cookies=cookies,
    headers=headers,
    json=json_data,
)

# Note: json_data will not be serialized by requests
# exactly as it was in the original request.
#data = '{"payload":"LBcrSlQrNHhyYzUjTCAmPRB4FFhQPz1Gb3RqMA==","sig":"2F0EC8C063820A5D6F27EE552637738D","v":1}'
#response = requests.post(
#    'https://www.xiniudata.com/api2/service/x_service/person_home/list_hot_industries',
#    cookies=cookies,
#    headers=headers,
#    data=data,
#)
print(type(response.text))