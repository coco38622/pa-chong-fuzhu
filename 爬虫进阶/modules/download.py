import requests
# 下面这个库自动检测网页的编码格式
import cchardet
# 下面这个库用于在调试模式下打印详细的错误信息
import traceback

# 以上三个库要自己用pip install安装

def download(url, timeout = 10, headers = None, debug = False, binary = False):
    """
    url：要下载的网页 URL
    timeout：超时时间（默认 10 秒）
    headers：自定义请求头（默认使用 Chrome 浏览器的 User-Agent）
    debug：是否开启调试模式（默认 False）
    binary：是否以二进制形式返回内容（默认 False，返回文本）
    """
    
    # 默认使用这个请求头
    _headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36'

    }
    
    redirected_url = url
    if headers:
        _headers = headers
        
    try:
        r = requests.get(url, headers=_headers, timeout=timeout)
        if binary:
            html = r.content
        else:
            encoding = cchardet.detect(r.content)['encoding']
            if not encoding:
                # 当编码检测失败时，默认使用utf-8
                encoding = 'utf-8'
            html = r.content.decode(encoding)
        status = r.status_code
        redirected_url = r.url
    except:
        if debug:
            traceback.print_exc()
        msg = 'failed download(下载失败): {}'.format(url)
        print(msg)
        if binary:
            html = b''
        else:
            html = ''
        status = 0
    return status, html, redirected_url