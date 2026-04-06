from DrissionPage import Chromium
from DrissionPage import ChromiumOptions
import requests
from hashlib import md5


class 超级鹰类():
    def __init__(self, username, password, soft_id):
        self.username = username
        password =  password.encode('utf8')
        self.password = md5(password).hexdigest()
        self.soft_id = soft_id
        self.base_params = {
            'user': self.username,
            'pass2': self.password,
            'softid': self.soft_id,
        }
        self.headers = {
            'Connection': 'Keep-Alive',
            'User-Agent': 'Mozilla/4.0 (compatible; MSIE 8.0; Windows NT 5.1; Trident/4.0)',
        }
    def PostPic(self, im, codetype):
        """
        im: 图片字节
        codetype: 题目类型 参考 http://www.chaojiying.com/price.html
        """
        params = {
            'codetype': codetype,
        }
        params.update(self.base_params)
        files = {'userfile': ('ccc.jpg', im)}
        r = requests.post('http://upload.chaojiying.net/Upload/Processing.php', data=params, files=files, headers=self.headers)
        return r.json()
    def PostPic_base64(self, base64_str, codetype):
        """
        im: 图片字节
        codetype: 题目类型 参考 http://www.chaojiying.com/price.html
        """
        # 先判断 是否存在这个字符串 data:image/
        if base64_str.find('data:image/') != -1:
            # data:image/png;base64, 替换掉
            base64_str = base64_str.split(',')[1]



        params = {
            'codetype': codetype,
            'file_base64':base64_str
        }
        params.update(self.base_params)
        r = requests.post('http://upload.chaojiying.net/Upload/Processing.php', data=params, headers=self.headers)
        return r.json()
    def PostPic_Url (self, url, codetype):
        img_respone =  requests.get(url)
        return self.PostPic(img_respone.content, codetype)
    def ReportError(self, im_id):
        """
        im_id:报错题目的图片ID
        """
        params = {
            'id': im_id,
        }
        params.update(self.base_params)
        r = requests.post('http://upload.chaojiying.net/Upload/ReportError.php', data=params, headers=self.headers)
        return r.json()
    



class 自动化浏览器类():
    
    def __init__(self):
        co = ChromiumOptions()
        co.incognito()  # 匿名模式
        self.browser = Chromium(addr_or_opts=co)
        self.tab = self.browser.latest_tab
    def _get_内部方法_获取元素(self,xpath_str, iframe_by = None):
        # 官方文档  x://xpath
        xpath = f"x:{xpath_str}"
        if iframe_by != None:
            teac_iframe = self.tab.ele(iframe_by)
            return teac_iframe.ele(xpath)
        return self.tab.ele(xpath)
    def 打开网址(self, url):
        self.tab.get(url)
    def 动作_浏览器输入(self, xpath_str, value):
        self._get_内部方法_获取元素(xpath_str).input(value)
    def 动作_浏览器点击(self, xpath_str):
        self._get_内部方法_获取元素(xpath_str).click()
    def 动作_保存图片(self, xpath_str):
        self._get_内部方法_获取元素(xpath_str).get_screenshot("save.png")
    def 动作_等待(self, time):
        self.tab.wait(time)
    def 坐标点选_从超级鹰(self,chaojiying_result,xpath_str):
        imgele = self._get_内部方法_获取元素(xpath_str)
        pic_str = chaojiying_result['pic_str']
        pic_list = pic_str.split('|')
        for pic in pic_list:
            pic_list = pic.split(',')
            x = int(pic_list[0])
            y = int(pic_list[1])
            imgele.click.at(x,y)
            self.动作_等待(0.5)
    def 坐标拖动_从超级鹰(self,chaojiying_result,xpath_str,iframe_by = None):
         pic_str = chaojiying_result['pic_str']
         x = int(pic_str.split(',')[0])
         xpath_button = self._get_内部方法_获取元素(xpath_str,iframe_by)
         xpath_button.drag(x-34,0,3)
        #  bilicha = 278/672
        #  xpath_button.drag(bilicha*x-45,0,3)


        
    def 属性_获取(self,xpath_str,属性,iframe_by = None):
        return self._get_内部方法_获取元素(xpath_str,iframe_by).attr(属性)        





if __name__ == '__main__':
    chaojiying = 超级鹰类('logicqianan', 'qianan123456.', '967127')
    autobrowser = 自动化浏览器类()
    autobrowser.打开网址("https://passport.jd.com/new/login.aspx?ReturnUrl=https%3A%2F%2Fwww.jd.com%2F%3Fcu%3Dtrue%26utm_source%3Dlianmeng__10__ntp.msn.cn%26utm_medium%3Dtuiguang%26utm_campaign%3Dt_2030767747_%26utm_term%3D5cdd74f0f1cf4372b1570782188ef8fd")
    autobrowser.动作_浏览器输入('//input[@id="loginname"]',"15612345678")
    autobrowser.动作_浏览器输入('//input[@id="nloginpwd"]',"123465")
    autobrowser.动作_浏览器点击('//a[@id="loginsubmit"]')
    autobrowser.动作_等待(2)
    # //div[@class='JDJRV-bigimg']//img
    base64_img =  autobrowser.属性_获取('//div[@class="JDJRV-bigimg"]//img', 'src')
    chaojiying_result = chaojiying.PostPic_base64(base64_img, 9901)
    autobrowser.坐标拖动_从超级鹰(chaojiying_result, '//div[@class="JDJRV-smallimg"]')


    # 9400136106193312670097
    # https://www.aftership.com/track
    # HMAC256  类似于 SHA256的一个变种
    # 加密方式和SHA256 类似 加密的结果长度也和SHA256一样
    # 但是唯一有一点不一样的是 HMAC256 加密 还需要一个单独的密钥
