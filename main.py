import flet as ft

def main(page: ft.Page):
    page.title = "Meu primeiro app Flet"
    page.bgcolor = "#faa2d8"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.add(
        ft.Text(value="Giandra"),
        ft.ElevatedButton("Clique aqui")
    )

ft.run(main)