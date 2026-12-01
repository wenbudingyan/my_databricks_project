# src/my_project/__init__.py

# 定义包的版本号
__version__ = "0.1.1"

def get_project_version():
    """
    返回当前项目的版本号。
    """
    return f"my-project v{__version__}"