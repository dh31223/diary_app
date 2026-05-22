"""
主窗口实现
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from backend.diary_backend import write_diary, read_all_diary, search_diary, delete_all_diary


ICON_PATH = Path(__file__).parent.parent / 'icon' / 'icon.png'


#导入包
import sys
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QVBoxLayout, QHBoxLayout, QPushButton,
    QTextEdit, QLabel, QMessageBox
)

from PyQt5.QtCore import Qt

class DiaryWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        
        self.setWindowTitle('个人日记本')
        self.setMinimumSize(600, 800)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)

        button_layout = QHBoxLayout()
        self.write_btn = QPushButton('写日记')
        self.read_btn = QPushButton("查看所有")
        self.search_btn = QPushButton("搜索")
        self.delete_btn = QPushButton("删除所有")
        self.clear_btn = QPushButton('清屏')
        button_layout.addWidget(self.write_btn)
        button_layout.addWidget(self.read_btn)
        button_layout.addWidget(self.search_btn)
        button_layout.addWidget(self.delete_btn)
        button_layout.addWidget(self.clear_btn)
        main_layout.addLayout(button_layout)

        input_layout = QHBoxLayout()
        input_layout.addWidget(QLabel("输入内容:"))
        self.input_line = QTextEdit()
        self.input_line.setMaximumHeight(200)
        input_layout.addWidget(self.input_line)
        main_layout.addLayout(input_layout)

        self.display_area = QTextEdit()
        self.display_area.setReadOnly(True)
        main_layout.addWidget(self.display_area)

        self.write_btn.clicked.connect(self.on_write_clicked)
        self.read_btn.clicked.connect(self.on_read_clicked)
        self.search_btn.clicked.connect(self.on_search_clicked)
        self.delete_btn.clicked.connect(self.on_delete_clicked)
        self.clear_btn.clicked.connect(self.on_clear_clicked)

    def on_write_clicked(self):
        """响应写日记按钮"""
        content = self.input_line.toPlainText().strip()
        if not content:
            QMessageBox.warning(self, "提示", "日记内容不能为空")
            return
        write_diary(content)
        self.display_area.append(f"日记已保存: {content[:30]}...")
        self.input_line.clear()

    def on_read_clicked(self):
        """查看所有日记按钮的响应"""
        read_all_diary()
        self.display_area.append(f"显示所有日记：{read_all_diary()}")

    def on_delete_clicked(self):
        """删除所有日记按钮的响应"""
        reply = QMessageBox.question(
            self, "确认删除",
            "确定要删除所有日记吗？此操作不可恢复。",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            delete_all_diary()
            self.display_area.append("所有日记已删除！")

    def on_search_clicked(self):
        """搜索按钮的响应"""
        keyword = self.input_line.toPlainText().strip()
        if not keyword:
            QMessageBox.warning(self, "提示", "请输入搜索关键词")
            return
        self.display_area.append(f"搜索 '{keyword}' 的结果：{search_diary(keyword)}")

    def on_clear_clicked(self):
        self.display_area.clear()
    


def main():
    print(ICON_PATH)
    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon(str(ICON_PATH)))
    window = DiaryWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()
