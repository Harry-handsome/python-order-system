"""專案設定集中管理。

路徑與密鑰只在這裡定義一次，其他模組一律從這裡匯入。
這樣做的理由：原本 DB_PATH 在 menu.py 算了兩次、setup_db.py 算了一次，
一旦有檔案被搬到子資料夾，Path(__file__).parent 就會指向不同位置，
造成「建立資料庫的程式」和「讀取資料庫的程式」各自操作不同的檔案。
"""

import os
from pathlib import Path

# 專案根目錄（本檔案所在的位置）
BASE_DIR = Path(__file__).parent

# SQLite 資料庫檔案
DB_PATH = BASE_DIR / "Menu.db"

# Flask session 簽章用金鑰
# 開發預設值僅供本機使用，正式環境必須由環境變數提供
SECRET_KEY = os.environ.get("SECRET_KEY", "dev-only-do-not-use-in-production")
