import flet as ft

def main(page: ft.Page):
    page.add(
        ft.Text(value="Giandra"),
        ft.ElevatedButton("Clique aqui")
    )

ft.run(main)