import subprocess
import flet as ft
from error_dict import translate_error
from output_dict import add_plain_notes

COMMANDS = {
    "看檔案": "ls -la",
    "現在在哪": "pwd",
    "系統資訊": "uname -a",
}

def main(page: ft.Page):
    page.title = "LTerm"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#18191b"
    page.padding = 16

    output_list = ft.ListView(expand=True, spacing=8, auto_scroll=True)
    output_box = ft.Container(
        content=output_list,
        bgcolor="#111214",
        border=ft.Border.all(1, "#2a2c30"),
        border_radius=8,
        padding=12,
        expand=True,
    )

    def add_log(text, color="#e4e6eb", bold=False):
        output_list.controls.append(
            ft.Text(text, color=color, size=15, selectable=True, weight=ft.FontWeight.BOLD if bold else None)
        )
        page.update()

    def clear_screen():
        output_list.controls.clear()
        add_log("畫面已清空。請點擊下方快捷按鈕或輸入中文指令。", "#8b949e")

    header = ft.Row(
        controls=[
            ft.Text("LTerm 極簡白話終端", size=20, weight=ft.FontWeight.BOLD, color="#ffffff"),
            ft.Row(
                controls=[
                    ft.TextButton("清空畫面", on_click=lambda _: clear_screen()),
                    ft.Image(src="logo.png", width=32, height=32, fit=ft.BoxFit.CONTAIN),
                ],
                spacing=12,
            ),
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
    )

    def run_cmd(cmd_text):
        cmd = cmd_text.strip()
        if not cmd:
            return
        cmd_input.value = ""
        add_log(f"\n> {cmd}", "#63b3ed", bold=True)

        real_cmd = COMMANDS.get(cmd, cmd)
        proc = subprocess.run(real_cmd, shell=True, text=True, capture_output=True)

        if proc.stdout:
            add_log(add_plain_notes(proc.stdout.strip()), "#e2e8f0")

        if proc.returncode != 0 or proc.stderr:
            err = proc.stderr.strip()
            add_log(f"[原始訊息] {err}", "#fc8181")
            add_log(translate_error(err), "#68d391", bold=True)

    quick_row = ft.Row(
        controls=[
            ft.ElevatedButton("看檔案", bgcolor="#2d3035", color="#ffffff", on_click=lambda _: run_cmd("看檔案")),
            ft.ElevatedButton("現在在哪", bgcolor="#2d3035", color="#ffffff", on_click=lambda _: run_cmd("現在在哪")),
            ft.ElevatedButton("系統資訊", bgcolor="#2d3035", color="#ffffff", on_click=lambda _: run_cmd("系統資訊")),
        ],
        wrap=True,
    )

    cmd_input = ft.TextField(
        hint_text="輸入中文指令（例如：看檔案）...",
        expand=True,
        bgcolor="#242528",
        border_color="#3a3d42",
        color="#ffffff",
        on_submit=lambda e: run_cmd(e.control.value),
    )
    send_btn = ft.ElevatedButton(
        "執行",
        bgcolor="#2b6cb0",
        color="#ffffff",
        height=50,
        on_click=lambda _: run_cmd(cmd_input.value),
    )

    page.add(header, output_box, quick_row, ft.Row([cmd_input, send_btn]))
    add_log("🚀 LTerm 獨立版已就緒！系統輸出會自動在旁邊附上白話說明。", "#a0aec0")

ft.run(main, assets_dir="assets")
