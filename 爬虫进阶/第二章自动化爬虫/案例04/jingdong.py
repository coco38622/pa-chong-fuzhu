from DrissionPage import ChromiumOptions, Chromium
import time
import random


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
    
    def url_codetype(self, url ,codetype):
        r = requests.get(url)
        return self.PostPic(r.content,codetype) 

class WebAutomation:
    
    # 类变量：代理池（可在外部修改）
    PROXIES = [
        "http://127.0.0.1:7890",
        "http://127.0.0.1:7891",
        "http://127.0.0.1:7892",
    ]
    def __init__(self, url=None, proxy=None):
        """
        初始化浏览器并设置代理
        
        参数:
            url (str): 默认打开的网址
            proxy (str): 代理地址，格式为'http://ip:port'
        """
        self.url = url
        self.proxy = proxy if proxy else self.random_proxy()

        # 创建浏览器配置对象
        co = ChromiumOptions()
        if self.proxy:
            co.set_proxy(self.proxy)

        # 连接浏览器
        self.browser = Chromium(addr_or_opts=co)
        self.tab = self.browser.latest_tab
        
    def random_proxy(self):
        """从代理池中随机选择一个代理"""
        import random
        return random.choice(self.PROXIES)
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
    
    def xpath_iframe_action(self, xpath_iframe: str, xpath_element: str, 
                        action_type: str = 'get_attribute', attribute: str = None,
                        timeout: int = 10, retry: int = 3) -> dict:
        """
        在 iframe 中执行元素操作（增强版）
        
        参数:
            xpath_iframe: iframe 的 XPath 表达式
            xpath_element: 目标元素的 XPath 表达式
            action_type: 操作类型 ['get_attribute', 'click', 'text']
            attribute: 需要获取的属性名称（仅当 action_type='get_attribute' 时需要）
            timeout: 单次查找超时时间（秒）
            retry: 最大重试次数

        返回:
            dict: {
                'status': 0/1,    # 0失败 1成功
                'data': 操作结果,
                'error': 错误信息
            }
        """
        result = {'status': 0, 'data': None, 'error': None}
        
        for attempt in range(1, retry+1):
            try:
                # 定位 iframe
                iframe = self.tab.get_frame(f"x:{xpath_iframe}", timeout=timeout)
                if not iframe:
                    result['error'] = f"第 {attempt} 次尝试：未找到 iframe [{xpath_iframe}]"
                    continue
                    
                print(f"[INFO] 成功定位 iframe: {xpath_iframe}")
                
                # 定位目标元素
                element = iframe.ele(f"x:{xpath_element}", timeout=timeout)
                if not element:
                    result['error'] = f"第 {attempt} 次尝试：未找到元素 [{xpath_element}]"
                    continue
                    
                print(f"[INFO] 成功定位元素: {xpath_element}")
                
                # 执行指定操作
                if action_type == 'get_attribute':
                    if not attribute:
                        raise ValueError("缺少属性名称参数")
                    result['data'] = element.attr(attribute)
                elif action_type == 'click':
                    element.click()
                    result['data'] = "点击成功"
                elif action_type == 'text':
                    result['data'] = element.text
                else:
                    raise ValueError(f"不支持的操作类型: {action_type}")
                    
                result['status'] = 1
                return result
                
            except Exception as e:
                result['error'] = f"第 {attempt} 次尝试失败: {str(e)}"
                print(f"[WARNING] {result['error']}")
                time.sleep(1)  # 重试间隔
        
        print(f"[ERROR] 操作最终失败: {result['error']}")
        return result
  
    def xpath_iframe_drag(self, xpath_iframe,xpath_element,offset_x,timeout=10):
        """在iframe中拖动指定元素
    
            参数:
                xpath_iframe: iframe的XPath路径
                xpath_element: 要拖动元素的XPath路径
                offset_x: X轴拖动距离（像素）
                timeout: 查找超时时间（秒），默认10
        """
        
        try:
            iframe = self.tab.get_frame(f"x:{xpath_iframe}", timeout=timeout)
            if iframe:
                print(f"[INFO] 成功找到iframe框架，XPath: {xpath_iframe}")
                element = iframe.ele(f"x:{xpath_element}", timeout=timeout)
                if element:
                    print(f"[INFO] 找到元素，XPath: {xpath_element}")
                    element.drag(offset_x)
                else:
                    print(f"[ERROR] 未找到 XPath 为 '{xpath_element}' 的滑块")
            else:
                print(f"[ERROR] 未找到 XPath 为 '{xpath_iframe}' 的iframe框架")
        except Exception as e:
            print(f"[EXCEPTION] 获取iframe框架失败: {e}")
        return self

    def xpath_drag(self,xpath,x,timeout=10):
        try:
            self.tab.actions.move_to(f"x:{xpath}")
            print(f"[INFO] 成功找到 XPath 为 '{xpath}' 的滑块,并移动鼠标至滑块位置")
            slider = self.tab.actions.hold(f"x:{xpath}")
            if slider:
                
                print(f"[INFO] 找到元素，XPath: {xpath}，下面将进行动作链")
                # 改进后的行为模式包含：初始延迟、加速、减速、微调等阶段
                time_list = [
                    0.1 + random.uniform(-0.1, 0.1),  # 初始延迟（加入随机因素）
                    0.2 + random.uniform(-0.1, 0.1),  # 加速阶段
                    0.25 + random.uniform(-0.1, 0.1),  # 快速滑动
                    0.38 + random.uniform(-0.1, 0.1),  # 减速阶段
                    0.2 + random.uniform(-0.1, 0.1),  # 微调阶段1
                    0.15 + random.uniform(-0.1, 0.1)   # 微调阶段2
                ]
                
                # 位移分配：初始移动(15%) + 加速(40%) + 减速(30%) + 微调(15%)
                fx = x
                x_list = [
                    fx * 0.15 * random.uniform(0.8, 1.2),
                    fx * 0.40 * random.uniform(0.9, 1.1),
                    fx * 0.30 * random.uniform(0.8, 1.2),
                    fx * 0.10 * random.uniform(0.5, 1.5),
                    random.randint(-5, 5),  # 最终微调
                    random.randint(-3, 3)   # 最后抖动
                ]
                
                # 确保总位移等于目标值（补偿计算误差）
                total_move = sum(x_list)
                if abs(total_move - fx) > 2:
                    x_list[-1] += (fx - total_move)
                
                for off_x,time in zip(x_list,time_list):
                    slider.move(offset_x=off_x,duration=time)
                slider.release()
                print("[INFO] 拖拽完成")
        except Exception as e:
            print(f"[EXCEPTION] 拖拽滑块失败: {e}")
        return self

    def xpath_arrtname(self, xpath, name, timeout=10):
        """获取指定元素的属性值
        
        参数:
            xpath: 元素XPath路径
            name: 要获取的属性名称
            timeout: 查找超时时间（秒），默认10
            
        返回:
            属性值字符串（成功时）或 self（失败时）
        """
        try:
            element = self.tab.ele(f"x:{xpath}", timeout=timeout)
            if element:
                print(f"[INFO] 成功找到元素，XPath: {xpath}")
                res = element.attr(name)
                if res is not None:
                    print(f"[SUCCESS] 获取属性成功: {name}={res}")
                    return res
                else:
                    print(f"[WARNING] 属性不存在: {name}")
            else:
                print(f"[ERROR] 元素未找到: {xpath}")
        except Exception as e:
            print(f"[EXCEPTION] 属性获取失败: {str(e)}")
        
        return self
    def close(self):
        """关闭浏览器"""
        self.browser.quit()
        print("[INFO] 浏览器已关闭")

    def get_tab(self):
        """获取当前标签页对象"""
        return self.tab

def main():
    """主函数"""
    WebAutomation.PROXIES = ["http://36.150.215.191:20068"]
    automation = WebAutomation()
    automation.open_website("https://www.jd.com/")
    automation.text_click("立即登录")
    automation.xpath_input("//input[@id='loginname']", "13712345678")
    automation.xpath_input("//input[@id='nloginpwd']", "12345678")
    time.sleep(2)
    automation.xpath_click("//a[@id='loginsubmit']")
    time.sleep(3)
    url_data =automation.xpath_arrtname("//div[@class='JDJRV-bigimg']//img",'src')
    print(url_data)
    base64_str = url_data.split(',')[1]
    chaojiying = Chaojiying_Client('coco0638', '2pq5to3c', '971100')
    res = chaojiying.PostPic_base64( base64_str, 9901)
    print(res)
    x = res['pic_str'].split(',')[0]
    offset_x = int(int(x)*342//360 -23)
    time.sleep(3)
    automation.xpath_drag("//div[@class='JDJRV-smallimg']",offset_x,timeout=10)
 
def test():
    time_list = [0,0,0.48,0.95,0.70,0.60,0,0,0]
    fx  = 300
    x_list = [-2,2,0.3*fx,0.4*fx,0.2*fx,0.1*fx,5,-8,3]
    # print(len(time))
    # print(len(x))
    for x,time in zip(x_list,time_list):
        print(x,time)
    
if __name__ == "__main__":
    main()
    # test()