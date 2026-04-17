import sys
from playwright.sync_api import sync_playwright

# 目標連線 URL
TARGET_URL = "https://example.com"

# 是否使用無頭模式 (Headless Mode)
# True = 不顯示瀏覽器視窗 (適合背景執行)
# False = 顯示瀏覽器視窗 (適合開發與除錯)
HEADLESS_MODE = False

def main():
    print("啟動 Playwright...")
    with sync_playwright() as p:
        try:
            print(f"啟動 Chromium 瀏覽器 (headless={HEADLESS_MODE})...")
            # 啟動瀏覽器
            browser = p.chromium.launch(headless=HEADLESS_MODE)

            # 開啟新內容與新分頁
            context = browser.new_context()
            page = context.new_page()

            print(f"正在連線至目標網頁: {TARGET_URL}")
            # 連線至目標網頁
            page.goto(TARGET_URL)

            print("網頁載入完成，準備執行自定義操作。")

            # ------------------------------------------------------------------
            # [TODO] 填寫您的網頁操作邏輯（點擊按鈕、輸入文字等）
            # ------------------------------------------------------------------

            # 範例：等待 3 秒讓使用者看一下畫面 (您可以刪除這行)
            page.wait_for_timeout(3000)

            # 在此填寫操作程式碼
            # page.locator("selector").click()
            # page.locator("selector").fill("text")

            # ------------------------------------------------------------------

        except Exception as e:
            print(f"執行過程中發生錯誤: {e}", file=sys.stderr)
        finally:
            print("正在關閉瀏覽器與釋放資源...")
            if 'context' in locals():
                context.close()
            if 'browser' in locals():
                browser.close()
            print("腳本執行結束。")

if __name__ == "__main__":
    main()
