# Hugging Face Spaces デプロイガイド

このガイドでは、作成した「季節判定アプリ」をHugging Face Spacesにデプロイし、無料でHTTPS公開する手順を説明します。

## 1. Hugging Face アカウントの準備
まだアカウントをお持ちでない場合は、[Hugging Face](https://huggingface.co/join) からアカウント作成（Sign Up）を行ってください。

## 2. Space (空のアプリ) の作成
1. [Hugging Face Spaces](https://huggingface.co/spaces) にアクセスします。
2. 画面右上の **"Create new Space"** ボタンをクリックします。
3. 以下の設定で作成します：
    - **Space name**: 任意の名前（例: `seasonal-word-classifier`）
    - **License**: 任意（例: `MIT`）
    - **Select the Space SDK**: **`Docker`** を選択してください。（これが重要です！）
        - *注: `Streamlit`や`Gradio`ではなく、必ず`Docker`を選んでください。*
    - **Visibility**: `Public`（誰でも閲覧可能）または `Private`（自分のみ）。

4. **"Create Space"** をクリックします。

## 3. ファイルのアップロード
Spaceが作成されると、セットアップ画面が表示されます。以下のいずれかの方法でファイルをアップロードします。

### 方法A: Webブラウザからアップロード (一番簡単)
1. 作成したSpaceのページで、**"Files"** タブをクリックします。
2. **"Add file"** -> **"Upload files"** を選択します。
3. 以下のファイル/フォルダをドラッグ＆ドロップで全てアップロードします：
    - `app.py`
    - `Dockerfile`
    - `requirements.txt`
    - `README.md` (メタデータが含まれています)
    - `static` フォルダ (中身ごと)
    - `ClassifySeason` フォルダ (もしモデルコードが含まれる場合)
    - `config.json`, `special_tokens_map.json`, `tokenizer_config.json`, `vocab.txt`
    - `model.safetensors` (※注: ファイルサイズが大きい場合、Webアップロードで失敗することがあります。その場合はGitを使ってください)
    - `infer_labels.py` (不要であればアップロードしなくても良いですが、あっても問題ありません)
4. 下部の **"Commit changes to main"** ボタンをクリックします。

### 方法B: Gitコマントラインを使用 (推奨)
Spaceのページに表示されるコマンドに従って、ローカルからPushします。
※ LFS (Large File Storage) が必要になる場合があります。

```bash
# 1. リポジトリをClone (SpaceのURLはご自身のものに置き換えてください)
git clone https://huggingface.co/spaces/<USERNAME>/<SPACE_NAME>

# 2. ファイルをコピー
# 手元のプロジェクトフォルダの中身を、Cloneしたフォルダに全てコピーします。

# 3. Push
cd <SPACE_NAME>
git add .
git commit -m "Initial commit"
git push
```

## 4. デプロイと確認
ファイルをアップロードすると、自動的にビルド（Building）が始まります。
- Spaceの上部に **"Building"** というステータスが表示されます。
- 数分待つと、**"Running"** に変わります。

**"Running"** になったら、アプリの画面が表示されます。これで公開完了です！
URL（`https://huggingface.co/spaces/<USERNAME>/<SPACE_NAME>`）を友人に送って使ってもらいましょう。

## 5. トラブルシューティング
- **Errorになる場合:** "Logs" タブを確認してください。エラーメッセージが出ています。
- **モデルファイルが大きい:** `model.safetensors` (約400MB) のアップロードに時間がかかる場合があります。
