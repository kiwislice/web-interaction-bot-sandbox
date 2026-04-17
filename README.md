# Web Automation Project

這是一個使用 Python 3 和 Playwright (同步 API) 建立的網頁自動化基礎專案。

## 系統需求

* Python 3.7+

## 環境設定與安裝

1. 建立虛擬環境 (建議)：
   ```bash
   python -m venv .venv
   ```

2. 啟動虛擬環境：
   * Windows:
     ```bash
     .venv\Scripts\activate
     ```
   * macOS / Linux:
     ```bash
     source .venv/bin/activate
     ```

3. 安裝 Python 套件：
   ```bash
   pip install -r requirements.txt
   ```

4. 安裝 Playwright 瀏覽器核心：
   ```bash
   playwright install
   ```

## 執行腳本

安裝完成後，即可執行腳本：

```bash
python momo_buy.py
```

您可以在 `momo_buy.py` 中修改 `headless` 參數來決定是否顯示瀏覽器視窗，並將自己的自動化邏輯填入 `[TODO]` 區塊。
