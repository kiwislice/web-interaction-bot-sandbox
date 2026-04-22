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
            # 網頁操作邏輯
            # ------------------------------------------------------------------

            # 點擊「八角」連結並等待頁面跳轉完成
            with page.expect_navigation():
                page.get_by_role("link", name="八角").click()

            # 在搜尋框輸入文字 "肉桂"
            page.get_by_placeholder("搜尋維基百科").fill("肉桂")

            # 點擊「搜尋」按鈕
            page.get_by_role("button", name="搜尋").click()

            # 選擇單選按鈕 (Radio Button) 「大」
            page.get_by_label("大").check()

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
