import requests

cookies = {
    'ct_m_track': 'source_bing-medium_cpc-content_se1136727',
    'ct_m_ori_search_from': 'bing',
    'vid': 'rozeGSKfA03nXry7qbBc53bQHtHBuOlLm68DU9aPkO6ElPVjvDfMyjn9GqJ2q99j',
    'Hm_lvt_4b4ce93f1c92033213556e55cb65769f': '1749524107,1749552586,1749873873,1749964714',
    'HMACCOUNT': 'B03FBF9329286F91',
    'ct_tgc': '41f94de1-84c7-4194-918e-8d4cf6c61968',
    'ct_m_postId_expries': '1750003199999',
    'ct_m_pv_postId_expries': '1750003199999',
    'ct_m_dvc_id': '41a4570c5059b1754340f3f63803810b',
    'ct_m_event_postId_expries': '1750003199999',
    'ct_m_flow_postId_expries': '1750003199999',
    'Hm_lpvt_4b4ce93f1c92033213556e55cb65769f': '1749969725',
    'ct_m_pv_postId': '2',
    'ct_m_sid1': '1749969732209-z5FqGX0u9l',
    'ct_m_sid2': '1749969732209-z5FqGX0u9l',
    'ct_m_pvid': '1',
    'ct_m_event_postId': '15',
    'JSESSIONID': '1khe5d3xw71i01qbm1pwzrhwaq',
    'ct_m_cat2_time': '1749969757756',
    'ct_m_cat2_id': '10001.0.3',
    'ct_m_label_id': '10',
    'ct_m_postId': '26',
    'ct_m_flow_postId': '9',
}

headers = {
    'accept': '*/*',
    'accept-language': 'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
    'content-type': 'application/x-www-form-urlencoded',
    'origin': 'https://www.ctyun.cn',
    'priority': 'u=1, i',
    'referer': 'https://www.ctyun.cn/h5/auth/login',
    'sec-ch-ua': '"Microsoft Edge";v="137", "Chromium";v="137", "Not/A)Brand";v="24"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36 Edg/137.0.0.0',
    'x-ctyun-accesstoken': 'null',
    'x-riskdevicesign': '41a4570c5059b1754340f3f63803810b',
    # 'cookie': 'ct_m_track=source_bing-medium_cpc-content_se1136727; ct_m_ori_search_from=bing; vid=rozeGSKfA03nXry7qbBc53bQHtHBuOlLm68DU9aPkO6ElPVjvDfMyjn9GqJ2q99j; Hm_lvt_4b4ce93f1c92033213556e55cb65769f=1749524107,1749552586,1749873873,1749964714; HMACCOUNT=B03FBF9329286F91; ct_tgc=41f94de1-84c7-4194-918e-8d4cf6c61968; ct_m_postId_expries=1750003199999; ct_m_pv_postId_expries=1750003199999; ct_m_dvc_id=41a4570c5059b1754340f3f63803810b; ct_m_event_postId_expries=1750003199999; ct_m_flow_postId_expries=1750003199999; Hm_lpvt_4b4ce93f1c92033213556e55cb65769f=1749969725; ct_m_pv_postId=2; ct_m_sid1=1749969732209-z5FqGX0u9l; ct_m_sid2=1749969732209-z5FqGX0u9l; ct_m_pvid=1; ct_m_event_postId=15; JSESSIONID=1khe5d3xw71i01qbm1pwzrhwaq; ct_m_cat2_time=1749969757756; ct_m_cat2_id=10001.0.3; ct_m_label_id=10; ct_m_postId=26; ct_m_flow_postId=9',
}

data = {
    'id': '1371234567',
    'loginFree': 'false',
    'loginType': 'password',
    'newMode': 'true',
    'other': '1371234567',
    'password': 'Te3AzXoJKmY=',
}

response = requests.post('https://www.ctyun.cn/gw/auth/Login', cookies=cookies, headers=headers, data=data)
