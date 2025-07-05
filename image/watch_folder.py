import time
import os
from PIL import Image
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# 現在のディレクトリを基準にした相対パス設定
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_FOLDER = os.path.join(CURRENT_DIR, "input")
OUTPUT_FOLDER = os.path.join(CURRENT_DIR, "output")

# フォルダが存在しない場合は作成
os.makedirs(INPUT_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

def process_image(filepath):
    try:
        if filepath.lower().endswith((".png", ".jpg", ".jpeg", ".webp")):
            img = Image.open(filepath).convert("RGB")
            # 元の画像の縦横比率を保持
            img.save(os.path.join(OUTPUT_FOLDER, os.path.splitext(os.path.basename(filepath))[0] + ".jpg"), "JPEG", quality=85, optimize=True)
            print(f"✅ Converted: {os.path.join(OUTPUT_FOLDER, os.path.splitext(os.path.basename(filepath))[0] + '.jpg')}")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    # 既存画像を一括処理して終了
    for filename in os.listdir(INPUT_FOLDER):
        filepath = os.path.join(INPUT_FOLDER, filename)
        if os.path.isfile(filepath):
            process_image(filepath)
    
    print("画像圧縮処理が完了しました。")
