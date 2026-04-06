from DrissionPage import Chromium
import time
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
    
    def xpath_click_at(self, xpath, res_chaojiying, timeout=10):
        """
        根据超级鹰 OCR 返回的坐标字符串，对指定 XPath 元素执行多个坐标的点击操作
        
        参数:
            xpath (str): 要点击的目标元素的 XPath 表达式
            res_chaojiying (dict): 超级鹰验证码识别接口返回的结果字典，需包含 'pic_str' 字段
                示例格式: {'pic_str': '87,251|34,151', 'err_str': 'OK', ...}
            timeout (int): 查找目标元素的最大等待时间（单位：秒），默认 10 秒
            
        返回:
            WebAutomation: 返回自身以支持链式调用
            
        功能说明:
            该方法用于处理滑块验证码、点选验证码等场景。
            支持多点点击，例如识别出多个验证码图片位置后依次点击。
            
        异常处理:
            - 如果 `res_chaojiying` 缺少 'pic_str' 字段，会打印错误并跳过点击
            - 如果找不到目标元素，会提示未找到并跳过点击
            - 每个坐标点都会单独捕获异常，不会因一个失败而中断后续点击
        """
        try:
            pic_str = res_chaojiying['pic_str']
            x_y_list = pic_str.split('|')
        except (KeyError, AttributeError) as e:
            print(f"[ERROR] 验证码结果格式错误: {e}")
            return self

        element = self.tab.ele(f"x:{xpath}", timeout=timeout)
        if not element:
            print(f"[ERROR] 未找到 XPath 为 '{xpath}' 的元素")
            return self

        for x_y in x_y_list:
            try:
                x, y = map(int, x_y.split(','))
                print(x, y)
                print(f"[INFO] 成功找到并点击 XPath 为 '{xpath}' 的元素的指定位置 ({x}, {y})")
                element.click.at(x, y)
            except (ValueError, IndexError) as ve:
                print(f"[ERROR] 坐标解析失败: {x_y}，错误详情: {ve}")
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
            path (str): 保存路径（可选）以当前工作目录为默认值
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
def main():
    """主函数，用于测试"""
    automation = WebAutomation("https://www.bilibili.com/")#你输入了Bilibili网址
    automation.open_website()#你打开了Bilibili首页
    automation.xpath_click("//span[contains(text(),'登录')]")#你点击了登录按钮
    automation.xpath_input("//input[@placeholder='请输入账号']",'13712345678')#你输入了用户名
    automation.xpath_input("//input[@placeholder='请输入密码']",'123456')#你输入了密码
    automation.xpath_click("//div[@class='btn_primary ']")#你点击了登录按钮
    time.sleep(3)#等待3秒钟
    automation.xpath_screenshot("//div[@class='geetest_panel_box geetest_no_logo geetest_panelshowclick']",name='pic.png')#你截图了验证码图片并保存为pic.jpg
    chaojiying  = Chaojiying_Client('coco0638', '2pq5to3c', '971100')#你创建了超级鹰客户端
    im = open('pic.png', 'rb').read()
    res_chaojiying = chaojiying.PostPic(im, 9004)
    automation.xpath_click_at("//div[@class='geetest_panel_box geetest_no_logo geetest_panelshowclick']",res_chaojiying,timeout=10)
    automation.text_click('确认')


def test():
    import os
    current_path = os.getcwd()
    print(f"当前工作路径是: {current_path}")
    
def test2():
    coord_str = str(87,251|34,151)
    return [tuple(map(int, point.split(','))) for point in coord_str.split('|')] 

if __name__ == '__main__':
    main()
  