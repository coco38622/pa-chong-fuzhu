from DrissionPage import Chromium
from DrissionPage import Chromium, ChromiumOptions
from DrissionPage.common import Settings

Settings.set_language('zh_cn')  # 设置为中文时，填入'zh_cn'
# tab = Chromium().latest_tab
# tab.get('http://DrissionPage.cn')
# C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe
path = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'  # 请改为你电脑内Chrome可执行文件路径
co = ChromiumOptions().set_browser_path(path)
# co = ChromiumOptions()
# 设置启动时最大化
co.set_argument('--start-maximized')
# co.no_imgs(True).mute(True)
# co.incognito()  # 匿名模式
# co.headless()  # 无头模式
page = Chromium(addr_or_opts=co)
tab = Chromium(co).latest_tab
tab.get('https://www.douyin.com/')
# tab.back()  
# tab.ele('@text()=教程').click()  # 点击文本为“教程”的元素
# tab.ele('@text()=进度').click()  # 点击文本为“进度”的元素