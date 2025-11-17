#!/usr/bin/env python3
"""
Hallo World Desktop Application
メインエントリーポイント
"""

import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QLabel, QWidget, QVBoxLayout
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont


class HalloWorldWindow(QMainWindow):
    """
    メインウィンドウクラス
    """

    def __init__(self):
        """
        ウィンドウの初期化
        """
        super().__init__()
        self.init_ui()

    def init_ui(self):
        """
        UIコンポーネントの初期化と配置
        """
        # ウィンドウの基本設定
        self.setWindowTitle("Hallo World App")
        self.setFixedSize(400, 300)

        # 中央ウィジェットの作成
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # レイアウトの作成
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # "Hallo World" ラベルの作成
        label = QLabel("Hallo World")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # フォント設定
        font = QFont()
        font.setPointSize(24)
        font.setBold(True)
        label.setFont(font)

        # スタイル設定
        label.setStyleSheet("""
            QLabel {
                color: #333333;
                padding: 20px;
            }
        """)

        # レイアウトにラベルを追加
        layout.addWidget(label)
        central_widget.setLayout(layout)

        # ウィンドウの背景色設定
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f5f5f5;
            }
        """)


def main():
    """
    アプリケーションのメイン関数
    """
    try:
        # QApplicationの作成
        app = QApplication(sys.argv)

        # メインウィンドウの作成と表示
        window = HalloWorldWindow()
        window.show()

        # アプリケーションのイベントループを実行
        sys.exit(app.exec())

    except Exception as e:
        print(f"エラーが発生しました: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
