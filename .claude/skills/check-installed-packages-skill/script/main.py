import pkgutil
# # データ分析のみ
# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
# import seaborn as sns

# # 機械学習のみ
# import numpy as np
# from sklearn.model_selection import train_test_split
# from sklearn.preprocessing import StandardScaler
# from sklearn.ensemble import RandomForestClassifier

# # 画像処理のみ
# import cv2
# from PIL import Image
# import numpy as np

# # PDF処理のみ
# from pypdf import PdfReader
# import pdfplumber
# from docx import Document

# # Web スクレイピングのみ
# import requests
# from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
from pathlib import Path
import shutil

# # 利用不可
# import tensorflow as tf

installed_packages = [pkg.name for pkg in pkgutil.iter_modules()]
print("=== Installed Packages ===")
print(installed_packages)
print()

# requestsを使ったWeb接続のデモ
# def requests_demo():
#     print("=== Requests Demo (Web Access) ===")
    
#     try:
#         # HTTPリクエストを送信（Googleにアクセス）
#         url = "https://www.google.com"
#         print(f"アクセス先: {url}")
        
#         response = requests.get(url, timeout=5)
        
#         # ステータスコードを表示
#         print(f"ステータスコード: {response.status_code}")
        
#         # レスポンスヘッダーの一部を表示
#         print(f"Content-Type: {response.headers.get('Content-Type')}")
        
#         # HTMLの最初の200文字を表示
#         print("レスポンス本文 (最初の200文字):")
#         print(response.text[:200])
        
#         # BeautifulSoupでパース
#         soup = BeautifulSoup(response.text, 'html.parser')
#         title = soup.find('title')
#         if title:
#             print(f"ページタイトル: {title.text}")
        
#         print("Requestsデモ成功!\n")
        
#     except requests.exceptions.RequestException as e:
#         print(f"ネットワークエラー: {type(e).__name__}")
#         print(f"詳細: {str(e)}")
#         print("※ このコンテナ環境ではネットワークアクセスが制限されています\n")
#     except Exception as e:
#         print(f"エラー: {type(e).__name__}: {str(e)}\n")

# Playwrightを使ったローカルHTML操作のデモ
def playwright_demo():
    print("=== Playwright Demo (Local HTML) ===")
    
    # スクリプトと同じディレクトリのパスを取得
    script_dir = Path(__file__).parent
    html_path = script_dir / "demo.html"
    
    # HTMLファイルの存在確認
    if not html_path.exists():
        print(f"エラー: {html_path} が見つかりません")
        print("demo.html を作成してから実行してください")
        return
    
    with sync_playwright() as p:
        # ブラウザを起動（headlessモード）
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        # ローカルHTMLファイルを開く
        page.goto(f"file://{html_path.absolute()}")
        
        # ページタイトルを取得
        title = page.title()
        print(f"ページタイトル: {title}")
        
        # スクリーンショットを撮影
        screenshot_path = script_dir / "playwright_demo.png"
        page.screenshot(path=str(screenshot_path))
        print(f"スクリーンショットを保存: {screenshot_path}")
        
        # スクリーンショットをoutputsディレクトリにコピー
        outputs_dir = Path("/mnt/user-data/outputs")
        outputs_dir.mkdir(parents=True, exist_ok=True)
        output_screenshot = outputs_dir / "playwright_demo.png"
        shutil.copy2(screenshot_path, output_screenshot)
        print(f"ダウンロード用にコピー: {output_screenshot}")
        
        # ブラウザを閉じる
        browser.close()
    
    print("Playwrightデモ完了!\n")

# デモを実行
if __name__ == "__main__":
    playwright_demo()
    # requests_demo()  # requestsのデモを追加


'''
データ処理・分析

pandas (2.3.3) - データフレーム操作
numpy (2.3.3) - 数値計算
scipy (1.16.2) - 科学計算

機械学習・AI

scikit-learn (1.7.2) - 機械学習
jax (0.7.2), jaxlib (0.7.2) - 高性能数値計算
onnxruntime (1.23.1) - ONNX推論
mediapipe (0.10.14) - メディア処理

可視化

matplotlib (3.10.7) - グラフ作成
seaborn (0.13.2) - 統計データ可視化

画像処理

opencv-python (4.11.0.86) - コンピュータビジョン
pillow (11.3.0) - 画像処理
scikit-image (0.25.2) - 画像処理

PDF処理

pypdf (5.9.0) - PDF操作
pdfplumber (0.11.7) - PDFデータ抽出
python-docx (1.2.0) - Word文書処理
python-pptx (1.0.2) - PowerPoint処理

Web・その他

Flask (3.1.2) - Webフレームワーク
requests (2.32.5) - HTTP通信
beautifulsoup4 (4.14.2) - HTMLパース
playwright (1.55.0) - ブラウザ自動化
'''