import sys
from os.path import abspath, join, dirname
import yaml

# 定位当前文件路径
current_file = abspath(__file__)  # main.py的绝对路径
project_root = abspath(join(current_file, "../../"))  
# 从当前文件路径向上一级，获取根目录路径
sys.path.append(project_root)
# 将路径添加到python搜索路径中，这样导包的时候就可以找到了

try:
    from data.db import DataBaseSqlite
    # from [模块路径] import[类/函数/变量名]
    
    # 使用相对路径，数据库文件会保存在data/db_folder/目录下
    # openfile = "data/db_folder/test.db"
    # with open读文件路径的文件
    with open("configs/config.yaml","r",encoding="utf-8") as f:
        # 解析成字典
        config = yaml.safe_load(f)
        # 索引字典的值得到文件路径
        openfile = config["Database"]["sqlite"]["StudentDB"]
        db = DataBaseSqlite(openfile)   
except ImportError as e:
    print(f"[ERROR] 导入模块失败: {str(e)}")
    print("请检查模块路径是否正确")
except Exception as e:
    print(f"[ERROR] 程序运行出错: {str(e)}")
    
# list = []    
#     # 假设有个data数据
# data1 = {
#     "stdname" : "sunminglang",
#     "class_name" : "1班",
#     "score" : 90,
#     "age" : 10,
#     "sex" : "男",
#     "stdnumber" : "1001"
# }

# data2 = {
#     "stdname" : "heyaoying",
#     "class_name" : "1班",
#     "score" : 80,
#     "age" : 14,
#     "sex" : "女",
#     "stdnumber" : "1002"
# }   

# for data in [data1, data2]:
#     list.append(data)
# for data in list:
#     db.Add_data("allstd",data)
deledict = {
    "id" : 1
}
db.DeleData("allstd",deledict)