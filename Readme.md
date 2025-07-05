使い方
１．書きたい記事の材料を「WordPress_資料.txt」に入れる
２．"WordPress"フォルダを右クリックで"Add directory to cursor chat"で参照してもらい、Chatで「記事作成して」と伝える
３．wordpress.txtに記事が完成するのでwordpressの記事作成画面にコピペ＆スラッグとタグもコピペ
４．画像作成プロンプト.txtのプロンプトをSoraに投げて画像作成→ダウンロード→image/inputフォルダに入れる
５．画像圧縮を起動：
   - 初回のみ：ターミナルで「pip install watchdog pillow」を実行
   - ターミナルで「cd WordPress/image」を実行
   - 「./run_image_watcher.bat」を実行
   - またはエクスプローラーでrun_image_watcher.batをダブルクリック
６．image/outputフォルダに完成したアイキャッチ画像が生成されるので、それを記事に入れる