# AI 自傳修飾小幫手

貼上 50～800 字的自傳或申請動機，選擇「正式」或「親切」語氣，按「開始改寫」查看改寫全文與修改建議。原文及改寫字數都不計空白與換行。

## 在 Windows 執行

使用 Python 3.11 或 3.12，在專案目錄開啟 PowerShell。第一次執行先建立虛擬環境並安裝套件。

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 離線試跑

```powershell
.\.venv\Scripts\python.exe ui.py --fake
```

開啟終端機顯示的本機網址。離線模式會原樣回傳文章，搭配三條範例建議，方便確認輸入、字數與畫面。停止服務請按 Ctrl+C。

### 使用 Groq 改寫

在專案根目錄的本機 `.env` 檔設定 `GROQ_API_KEY`，每行使用 `名稱=值` 格式。金鑰只放在本機，請勿提交或分享。可先執行 `git check-ignore -v .env` 確認 Git 已忽略這個檔案。

```powershell
.\.venv\Scripts\python.exe ui.py
```

線上模式會把文章和選定的語氣送往 Groq 的 `openai/gpt-oss-20b` 模型。測試時建議使用虛構內容，避免輸入個人聯絡資訊。
