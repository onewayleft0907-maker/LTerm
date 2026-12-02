# Lermux 正常執行輸出白話對照字典

OUTPUT_NOTES = {
    "drwx": "📁 [白話：這是一個資料夾]",
    "-rw-": "📄 [白話：這是一個一般檔案]",
    "total ": "📊 [白話：以下列出這個資料夾裡的總項目]",
    "/data/data/com.termux/files/home": "🏠 [白話：你目前在 Termux 的預設個人家目錄]",
    "aarch64": "⚙️ [白話：你的平板處理器是 64 位元 ARM 架構]",
    "Linux localhost": "🐧 [白話：底層正在運行 Linux 核心系統]",
    "Done": "✅ [白話：全部處理完成了！]",
    "Successfully installed": "🎉 [白話：套件已經成功安裝好囉！]",
    "Already up to date": "✨ [白話：已經是最新版本，不用再更新了]",
    "Reading package lists": "🔍 [白話：正在讀取軟體清單...]",
}

def add_plain_notes(raw_output: str) -> str:
    if not raw_output:
        return ""
    result_lines = []
    for line in raw_output.splitlines():
        note = ""
        for key, plain_text in OUTPUT_NOTES.items():
            if key in line:
                note = f"   ◀ {plain_text}"
                break
        result_lines.append(f"{line}{note}")
    return "\n".join(result_lines)
