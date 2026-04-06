import requests

cookies = {
    'btoken': 'NYQXY8YXOIGHK0E8PH9STFLAZ03379E7',
    'Hm_lvt_42317524c1662a500d12d3784dbea0f8': '1748934449,1748941141,1748948363,1748957234',
    'Hm_lpvt_42317524c1662a500d12d3784dbea0f8': '1748957234',
    'HMACCOUNT': 'B03FBF9329286F91',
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
    # 'cookie': 'btoken=NYQXY8YXOIGHK0E8PH9STFLAZ03379E7; Hm_lvt_42317524c1662a500d12d3784dbea0f8=1748934449,1748941141,1748948363,1748957234; Hm_lpvt_42317524c1662a500d12d3784dbea0f8=1748957234; HMACCOUNT=B03FBF9329286F91',
}

json_data = {
    'payload': 'LBc3V0I6ZGB5bXsxTCQnPRBuBhgbPj1fJDpwd2R1Tw==',
    'sig': '0578FF2B362C94D94B5D1E15BA74002E',
    'v': 1,
}

response = requests.post(
    'https://www.xiniudata.com/api2/service/x_service/person_industry_list/list_industries_by_sort',
    cookies=cookies,
    headers=headers,
    json=json_data,
)

# Note: json_data will not be serialized by requests
# exactly as it was in the original request.
#data = '{"payload":"LBc3V0I6ZGB5bXsxTCQnPRBuBhgbPj1fJDpwd2R1Tw==","sig":"0578FF2B362C94D94B5D1E15BA74002E","v":1}'
#response = requests.post(
#    'https://www.xiniudata.com/api2/service/x_service/person_industry_list/list_industries_by_sort',
#    cookies=cookies,
#    headers=headers,
#    data=data,
#)
print(response.text)