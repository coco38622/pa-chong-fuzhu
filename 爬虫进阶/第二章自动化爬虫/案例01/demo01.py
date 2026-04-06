
from DrissionPage import Chromium
import time
from DrissionPage.common import Settings

Settings.set_language('zh_cn')  # 设置为中文时，填入'zh_cn'

from DrissionPage import ChromiumOptions

path = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'  # 请改为你电脑内Chrome可执行文件路径
ChromiumOptions().set_browser_path(path).save()

import requests
from hashlib import md5

class Chaojiying_Client(object):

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


class WebAutomation:
    def __init__(self, url=None):
        self.browser = Chromium()
        self.tab = self.browser.latest_tab
        self.url = url

    def open_website(self, url=None):
        """打开指定网址"""
        target_url = url or self.url
        if not target_url:
            raise ValueError("URL 不能为空")
        self.tab.get(target_url)
        print(f"[INFO] 已打开网页: {target_url}")
        return self

    def text_click(self, text, timeout=10):
        """
        点击包含指定文本的元素
        
        参数:
            text (str): 要点击的文本内容
            timeout (int): 查找元素的最大等待时间
            
        返回:
            WebAutomation: 返回自身以支持链式调用
        """
        try:
            element = self.tab.ele(f'@text()={text}', timeout=timeout)
            if element:
                print(f"[INFO] 成功找到并点击文本为 '{text}' 的元素")
                element.click()
            else:
                print(f"[ERROR] 未找到文本为 '{text}' 的元素,推荐使用xpath_click函数")
        except Exception as e:
            print(f"[EXCEPTION] 点击文本失败: {e}")
        return self

    def xpath_click(self, xpath, timeout=10):
        """
        点击指定 XPath 的元素
        
        参数:
            xpath (str): 元素的 XPath 表达式
            timeout (int): 查找元素的最大等待时间
            
        返回:
            WebAutomation: 返回自身以支持链式调用
        """
        try:
            element = self.tab.ele(f"x:{xpath}", timeout=timeout)
            if element:
                print(f"[INFO] 成功找到并点击 XPath 为 '{xpath}' 的元素")
                element.click()
            else:
                print(f"[ERROR] 未找到 XPath 为 '{xpath}' 的元素")
        except Exception as e:
            print(f"[EXCEPTION] 点击元素失败: {e}")
        return self

    def xpath_input(self, xpath, text, timeout=10, clear=True):
        """
        在指定 XPath 的输入框中输入文本
        
        参数:
            xpath (str): 输入框的 XPath 表达式
            text (str): 要输入的文本内容
            timeout (int): 查找元素的最大等待时间
            clear (bool): 是否先清空已有内容
            
        返回:
            WebAutomation: 返回自身以支持链式调用
        """
        try:
            element = self.tab.ele(f"x:{xpath}", timeout=timeout)
            if element:
                print(f"[INFO] 成功找到输入框，XPath: {xpath}")
                if clear:
                    element.clear()
                element.input(text)
                print(f"[SUCCESS] 已在 XPath: {xpath} 中输入: {text}")
            else:
                print(f"[ERROR] 未找到 XPath 为 '{xpath}' 的输入框")
        except Exception as e:
            print(f"[EXCEPTION] 输入失败: {e}")
        return self
    
    def xpath_screenshot(self, xpath, path=None, name=None, timeout=10):
        import os
        from datetime import datetime
        """
        截图指定XPath的元素，并支持链式调用
        
        参数:
            xpath (str): 元素的XPath表达式
            path (str): 保存路径（可选）
            name (str): 文件名（可选），如果不指定将使用时间戳生成文件名
            timeout (int): 查找元素的最大等待时间
            
        返回:
            WebAutomation: 返回自身以支持链式调用
        """
        try:
            # 定位元素
            element = self.tab.ele(f"x:{xpath}", timeout=timeout)
            
            if not element:
                print(f"[ERROR] 未找到 XPath 为 '{xpath}' 的元素")
                self.last_screenshot_success = False
                return self

            # 设置默认保存路径
            if path is None:
                path = os.getcwd()

            # 创建目录（如果不存在）
            os.makedirs(path, exist_ok=True)

            # 生成默认文件名
            if name is None:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                name = f"screenshot_{timestamp}.png"

            # 执行截图
            element.get_screenshot(path=path, name=name)
            print(f"[SUCCESS] 已截图元素，XPath: {xpath}，保存路径: {os.path.join(path, name)}")
            self.last_screenshot_success = True

        except Exception as e:
            print(f"[EXCEPTION] 截图失败: {e}")
            self.last_screenshot_success = False

        return self

    def close(self):
        """关闭浏览器"""
        self.browser.quit()
        print("[INFO] 浏览器已关闭")

    def get_tab(self):
        """获取当前标签页对象"""
        return self.tab

def open_website(url):
    """
    你只需要输入网址，就可以打开网页
    """
    from DrissionPage import Chromium
    tab = Chromium().latest_tab
    tab.get(url)
    return tab  

def text_click(tab, text, timeout=10):
    """
    点击指定文本的元素，并添加容错机制
    
    参数:
    tab (ChromiumTab): 浏览器标签页对象
    text (str): 要点击的元素的文本内容
    timeout (int): 最大等待时间（秒）
    
    返回:
    bool: 是否成功点击
    """
    try:
        # 等待元素出现（最多等待 timeout 秒）
        element = tab.ele(f'@text()={text}', timeout=timeout)
        
        if element:
            print(f"[INFO] 成功找到元素: {text}")
            element.click()
            print(f"[SUCCESS] 已点击元素: {text}")
            return True
        else:
            print(f"[ERROR] 未找到文本为 '{text}' 的元素,推荐使用xpath_click函数")
            return False
            
    except Exception as e:
        print(f"[EXCEPTION] 文本点击元素失败: {e}")
        return False
   
def xpath_click(tab, xpath, timeout=10):
    """
    点击指定 XPath 的元素，并增加错误处理和日志提示
    
    参数:
        tab (Page): DrissionPage 页面对象
        xpath (str): 要点击的元素的 XPath 表达式
        timeout (int): 查找元素的最大等待时间（秒）
    
    返回:
        bool: 点击是否成功
    """
    try:
        # 使用显式等待 + 超时控制
        element = tab.ele(f"x:{xpath}", timeout=timeout)
        
        if element:
            print(f"[INFO] 成功找到元素，XPath: {xpath}")
            element.click()
            print(f"[SUCCESS] 已点击元素，XPath: {xpath}")
            return True
        else:
            print(f"[ERROR] 未找到指定 XPath 的元素: {xpath}")
            return False
            
    except Exception as e:
        print(f"[EXCEPTION] xpath点击元素失败，XPath: {xpath}，错误信息: {e}")
        return False

def xpath_input(tab, xpath, text, timeout=10, clear=True):
    """
    在指定 XPath 的元素中输入文本，并增加清除内容选项
    
    参数:
        tab (Page): DrissionPage 页面对象
        xpath (str): 要操作的元素的 XPath 表达式
        text (str): 要输入的文本内容
        timeout (int): 查找元素的最大等待时间（秒）
        clear (bool): 是否在输入前清空原有内容，默认为 True
        
    返回:
        bool: 输入是否成功
    """
    try:
        element = tab.ele(f"x:{xpath}", timeout=timeout)
        
        if element:
            print(f"[INFO] 成功找到元素，XPath: {xpath}")
            
            if clear:
                element.clear()  # 清除已有内容
            
            element.input(text)
            print(f"[SUCCESS] 已输入文本 '{text}' 到元素，XPath: {xpath}")
            return True
            
        else:
            print(f"[ERROR] 未找到指定 XPath 的元素: {xpath}")
            return False
            
    except Exception as e:
        print(f"[EXCEPTION] xpath输入元素失败，XPath: {xpath}，错误信息: {e}")
        return False

def main():
    """
    你可以在这里测试你的函数
    """
    url = 'https://www.chaojiying.com/'#你填入网址
    automation = WebAutomation(url)
    automation.open_website()
    automation.xpath_click("//a[contains(text(),'登录/注册')]")#你点击了登录/注册按钮
    automation.xpath_input("//input[@id='user']", 'coco0638')#你输入了用户名
    automation.xpath_input("//input[@id='pass']", '2pq5to3c')#你输入了密码
    # automation.get_tab().ele("x://form[@method='post']//img").get_screenshot(path='./第二章自动化爬虫./案例01',name='pic.jpg')#你截图了验证码图片并保存为pic.jpg
    automation.xpath_screenshot("//form[@method='post']//img",path='./第二章自动化爬虫./案例01',name='pic.jpg')#你截图了验证码图片并保存为pic.jpg
    chaojiying = Chaojiying_Client('coco0638', '2pq5to3c', '971100')
    im = open('./第二章自动化爬虫./案例01/pic.jpg', 'rb').read()  # 读取验证码图片
    m = chaojiying.PostPic(im,3004)['pic_str']#你使用超级鹰识别验证码
    automation.xpath_input("//form[@method='post']//input[@id='auth']", m)#你手动输入了验证码
    automation.xpath_click("//form[@method='post']//button[@type='submit'][contains(text(),'登录')]")#你点击了登录按钮

if __name__ == '__main__':
    main()
