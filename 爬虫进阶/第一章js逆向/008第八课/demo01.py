# QXNXclJtVnc5Mlg5S3Z2Zi9JVU1tbWxRRVRNWnlTMkFBMEVibG…XWVVXZnF2NE95NzljeThXNjhVU1hqZzU4emlGWUlRS05WbA==
# QXNXclJtVnc5Mlg5S3Z2Zi9JVU1tbWxRRVRNWnlTMkFBMEVibGhHRjZMZ3NKMCtpQ2YrOXpnRGtnVFFQQlJOMlEwV1JVYVN1UmxZT05CaytEL3dMbkwzdjZJbDBRSDJ0MVlBUk9URUdENlRxSElIZVF6cG9HQkpUZzRYeWJGMXVlWkxNSmhWWUFTUTRsenRDQ0Vpb2FxalBZeVo1YXJ0WEQxQnZmSGMxeUVpZWIxQnhXdnBTRVdpL1BMcytTVW03bjd2OFM2WHN5TmNmcCt1MXNIKzhMMFdjOHlwOEc4QVoyWXExa1dvbUVpK1hsc2psUkJiOEZPWDdBU0hMTUg4QmtVQzU3VXlPZHl5SE5ka21Ma1Q4L1FIdGpKQkpvNXUvSU5MVDFHWGh0Q1ExYkpQK2JQeW5KWDB0aHhZTHFmRDdiWGMyZUlySUJNekNIb3ZiZk01WVZXdXRYcFJITmg1RS94ZEZZbzBlajlnNStlTzJpQ1FrZktFd3hFbjZmcGVaU2dJb3FqVHh2cDBEYjlhN1A4VXJ0YVVMMEc2SEVsdzdtZXJaRTUvVlBvN0pvUGdKZ3gvanBNSEVpY1N2WkdLdjRWamc3MTZpMEZjclNLajAxaVF4M2FqRTNKOExCYzY4bjFRdnhDNHd0ajBxZll3NnMvT1VCdnBsYVVGZm52MTN2Q1RrTEozNkFXWDhETG5LOURtOFBHWHNGYnRBRlk5NzBZMytzQnJwRUlhcEtjbUFuWHJZZWV6bXNYQWd1V2ZIU3pXems1c01QcUYyZERpQ1hMeWdZeTVHakZxWFFsVXFkNVUwVnZlV1p4bDBGV2JxaXVGclU5RytSVWN6TDNMeA==

import requests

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

get_data()