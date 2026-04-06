
import hmac
from hashlib import sha256

# 原始消息和密钥
message = "9400136106193312670097-2408:8352:44d:e4b1:9db1:a236:79d7:9522-2025-06-20-sXJNn4FLqbiy#%gHERHC9v13TLmF#Lns".encode('utf-8')     # 要加密的消息（需为 bytes）
secret_key = "sXJNn4FLqbiy#%gHERHC9v13TLmF#Lns".encode('utf-8')  # 密钥（也需为 bytes）

# 使用 hmac.new() 创建 HMAC 对象，并指定 sha256 作为哈希算法
signature = hmac.new(secret_key, message, sha256).hexdigest()

# 输出结果
print("HMAC-SHA256 签名结果：")
print(signature)

# HMAC-SHA256 签名结果：
# f0dfdc7d57eaa835b0419aabcf1256dba48a33e46671917f741e7c6bf4df1749

# a = "柠檬老师,我的女神"


# print(a.find("柠檬老师的男神是宇将军"))




# print(a.split("老师,我的")[0]+a.split("老师,我的")[1])

# 题目1  我想输出最终结果   柠檬女神  a.split("老师,我的")[0]+a.split("老师,我的")[1]
# 题目2  我想输出最终结果   我的女神柠檬  print(a.split(',')[1]+a.split(',')[0][0:2])




通过网盘分享的文件：
链接: https://pan.baidu.com/s/1LQnhuKLCw5j9_ksACIVkXg?pwd=mh5n 提取码: mh5n 复制这段内容后打开百度网盘手机App，操作更方便哦 
--来自百度网盘超级会员v6的分享