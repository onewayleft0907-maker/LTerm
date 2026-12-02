ERROR_TRANSLATIONS = {
    "Permission denied": "❌ 【權限不足】系統把這道門鎖起來了。\n👉 建議：確認檔案權限或是否有修改權。",
    "command not found": "❓ 【找不到指令】系統聽不懂這個詞，或還沒安裝該工具。\n👉 建議：檢查拼字，或先輸入「安裝 工具名稱」。",
    "No such file or directory": "🔍 【找不到檔案或資料夾】這個位置裡沒有你要找的東西。\n👉 建議：輸入「1」或「看檔案」確認名稱與大小寫。",
    "Is a directory": "📁 【這是資料夾不是檔案】你把資料夾當成一般檔案執行了。\n👉 建議：請先進入資料夾裡面，再指定檔案。",
    "Not a directory": "📄 【這不是資料夾】你試圖進入一個一般檔案。\n👉 建議：檔案只能開啟或執行，不能當資料夾切換。",
    "No space left on device": "💾 【儲存空間已滿】平板可用空間不夠放這個檔案了。\n👉 建議：清理不需要的下載檔或暫存資料後再試。",
    "Connection refused": "🔌 【連線被拒絕】目標伺服器沒有開啟，或端口沒開。\n👉 建議：確認本地服務是否已經啟動。",
    "Could not resolve host": "🌐 【找不到網址或沒網路】連不上這個網站。\n👉 建議：檢查平板 Wi-Fi 網路或網址拼字。",
    "Address already in use": "🚦 【通道被佔用了】同一個程式已經在背景跑著。\n👉 建議：先把舊的關掉，或換一個端口號碼。",
    "SyntaxError": "📝 【語法寫錯了】標點符號、括號或排法不符合規矩。\n👉 建議：檢查括號有沒有成對、冒號是不是打成全形。",
    "IndentationError": "📏 【縮排沒對齊】Python 非常看重每行開頭的空格數量。\n👉 建議：檢查「如果」、「重複」底下的那幾行開頭有沒有對齊。",
    "NameError": "🏷️ 【不認識這個名字】用到了一個還沒取名字的變數或功能。\n👉 建議：檢查變數名稱有沒有拼錯，或是否還沒設定就先用。",
    "TypeError": "🧩 【類型不搭配】把兩種不同性質的東西硬湊在一起（例如文字加數字）。\n👉 建議：確認資料是純數字還是文字。",
    "ModuleNotFoundError": "📦 【缺少擴充套件】程式需要用到某個外掛工具，但還沒安裝。\n👉 建議：先安裝對應套件（pip install 套件名）。",
    "ZeroDivisionError": "➗ 【除以零錯誤】數學上任何數字都不能除以 0 喔！\n👉 建議：檢查算式裡的分母是不是變成了 0。"
}

def translate_error(raw_error: str) -> str:
    if not raw_error:
        return ""
    raw_lower = raw_error.lower()
    for key, plain_msg in ERROR_TRANSLATIONS.items():
        if key.lower() in raw_lower:
            return plain_msg
    return "🤔 【未知的系統訊息】字典裡暫時沒有這句話的翻譯，建議檢查拼字或記錄下來擴充進字典！"
