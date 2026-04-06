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
        params = {
            'codetype': codetype,
            'file_base64':base64_str
        }
        params.update(self.base_params)
        r = requests.post('http://upload.chaojiying.net/Upload/Processing.php', data=params, headers=self.headers)
        return r.json()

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
    def _get_内部方法_获取元素(self,xpath_str):
        xptah = f"x:{xpath_str}"
        return self.tab.ele(xptah)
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
    def 坐标处理_从超级鹰(self,chaojiying_result,xpath_str):
        imgele = self._get_内部方法_获取元素(xpath_str)
        pic_str = chaojiying_result['pic_str']
        pic_list = pic_str.split('|')
        for pic in pic_list:
            pic_list = pic.split(',')
            x = int(pic_list[0])
            y = int(pic_list[1])
            print(x,y)
            imgele.click.at(x,y)
            self.动作_等待(0.5)







if __name__ == '__main__':
    chaojiying = 超级鹰类('coco0638', '2pq5to3c', '971100')
    autobrowser = 自动化浏览器类()
    autobrowser.打开网址("https://www.bilibili.com/")
    autobrowser.动作_浏览器点击('//span[contains(text(),"登录")]')
    autobrowser.动作_浏览器输入('//input[@placeholder="请输入账号"]',"15612345678")
    autobrowser.动作_浏览器输入('//input[@placeholder="请输入密码"]',"123456")
    autobrowser.动作_浏览器点击('//div[@class="btn_primary "]')
    autobrowser.动作_等待(2)
    autobrowser.动作_保存图片('//div[@class="geetest_panel_next"]')
    im = open('save.png', 'rb').read()
    chaojiying_result = chaojiying.PostPic(im, 9004)
    print(chaojiying_result)
    autobrowser.坐标处理_从超级鹰(chaojiying_result,'//div[@class="geetest_panel_next"]')
    autobrowser.动作_浏览器点击('//div[@class="geetest_commit_tip"]')


    
    
    
    
