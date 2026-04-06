#存储数据为 期号 开奖日期 红旗 + 蓝球
# 实现模糊查询 例如 任意输入几个数据 能够根据历史数据计算中奖概率
import requests

cookies = {
    'PHPSESSID': 'q0jc9djk1a9ksp79b1fjkpe5d1',
    'Hm_lvt_692bd5f9c07d3ebd0063062fb0d7622f': '1754748692',
    'HMACCOUNT': 'B03FBF9329286F91',
    'Hm_lvt_12e4883fd1649d006e3ae22a39f97330': '1754748692',
    '_gid': 'GA1.2.2002804319.1754748692',
    'Hm_lpvt_12e4883fd1649d006e3ae22a39f97330': '1754748987',
    '_ga': 'GA1.1.1571221805.1754748692',
    'Hm_lpvt_692bd5f9c07d3ebd0063062fb0d7622f': '1754748987',
    '_ga_9FDP3NWFMS': 'GS2.1.s1754748691$o1$g1$t1754749408$j60$l0$h0',
    'SERVERID': 'ae94e52261a9f5bd3d709de0651cce7f|1754749414|1754748691',
}

headers = {
    'Accept': '*/*',
    'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
    'Connection': 'keep-alive',
    'Referer': 'https://www.zhcw.com/',
    'Sec-Fetch-Dest': 'script',
    'Sec-Fetch-Mode': 'no-cors',
    'Sec-Fetch-Site': 'same-site',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36 Edg/138.0.0.0',
    'sec-ch-ua': '"Not)A;Brand";v="8", "Chromium";v="138", "Microsoft Edge";v="138"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    # 'Cookie': 'PHPSESSID=q0jc9djk1a9ksp79b1fjkpe5d1; Hm_lvt_692bd5f9c07d3ebd0063062fb0d7622f=1754748692; HMACCOUNT=B03FBF9329286F91; Hm_lvt_12e4883fd1649d006e3ae22a39f97330=1754748692; _gid=GA1.2.2002804319.1754748692; Hm_lpvt_12e4883fd1649d006e3ae22a39f97330=1754748987; _ga=GA1.1.1571221805.1754748692; Hm_lpvt_692bd5f9c07d3ebd0063062fb0d7622f=1754748987; _ga_9FDP3NWFMS=GS2.1.s1754748691$o1$g1$t1754749408$j60$l0$h0; SERVERID=ae94e52261a9f5bd3d709de0651cce7f|1754749414|1754748691',
}

params = {
    # 'callback': 'jQuery1122010865455006504265_1754748986984',
    'transactionType': '10001001',
    'lotteryId': '1',
    'issueCount': '999999',
    'startIssue': '',
    'endIssue': '',
    'startDate': '',
    'endDate': '',
    'type': '0',
    'pageNum': '1',
    'pageSize': '3337',
    'tt': '0.0.1663063830449263',
    '_': '1754748986989',
}

response = requests.get('https://jc.zhcw.com/port/client_json.php', params=params, cookies=cookies, headers=headers)

# print(response.text)
# split_data = response.text.split('(')[1]
# print(split_data)
# unicode = b'\\u4f60\\u597d'
# re = response.text.decode("unicode_escape")
# print(re)
unicode = response.text
re = unicode.encode('utf-8').decode('unicode_escape')
print(re)
