#data/db/__init__.py
from .sqlitedb import DataBaseSqlite
# 暴露类，以便外部导入
# DataBaseSqlite是类名
# sqlitedb是文件名
# .表示当前目录