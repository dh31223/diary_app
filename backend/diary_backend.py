"""
日记本后端模块
提供日记数据的读取、搜索、删除功能
用 pathlib 进行文件操作
"""

#导入包
from pathlib import Path
from datetime import date

# 记录日记本文件的目录
# Path(__file__)表示当前文件路径

DIARY_FILE = Path(__file__).parent.parent / "diary.txt"



def _ensure_diary_file():
    """确保日记文件存在，如果不存在就创建"""
    if not DIARY_FILE.exists():
        DIARY_FILE.touch()
    

def write_diary(content: str) -> bool:
    """写入一篇日记，自动添加时间"""
    try:
        _ensure_diary_file()
        today = date.today().isoformat()
        # 追加模式打开，以utf-8为编码
        with open(DIARY_FILE, 'a', encoding = 'utf-8') as f:
            f.write(f'\n【{today}】\n')
            f.write(content + '\n')
        return True
    except Exception as e:
        print(f'出现错误{e}')
        return False
    
def read_all_diary() -> str | None:
    """用来阅读全部日记的"""

    if not DIARY_FILE.exists():
        return None
    
    try:
        content = DIARY_FILE.read_text(encoding = 'utf-8')
        if content.strip() == '':
            return None
        return content
    except Exception as e:
        print(f'出现了错误{e}')
        return None

def search_diary(keyword: str) -> list[str]:
    """检索日记，进行关键词搜索"""
    if not DIARY_FILE.exists():
        return []
    matches = []
    try:
        with open(DIARY_FILE, 'r', encoding = 'utf-8') as f:
            for line in f.readlines():
                if keyword in line:
                    matches.append(line.strip())
        return matches
    except Exception as e:
        print(f'出现错误{e}')
        return []
    

def delete_all_diary() -> bool:
    """删除所有日记"""
    if not DIARY_FILE.exists():
        _ensure_diary_file()
        return True
    try:
        DIARY_FILE.write_text("", encoding="utf-8")
        return True
    except Exception as e:
        print(f'出现错误{e}')
        return False



if __name__ == '__main__':

    write_diary('Hello World!')
    print(read_all_diary())
    print('=' * 20)
    write_diary('Hello diary!')
    print('=' * 20)
    write_diary('1 diary!')
    print('=' * 20)
    write_diary('2 diary!')
    print('=' * 20)
    print(search_diary('World'))




