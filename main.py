import flet as ft


def main(page: ft.Page):
    page.title = 'Мое первое приложение'
    page.theme_mode = ft.ThemeMode.LIGHT
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    greeting_history = []
    favorities = []
    greeting_text = ft.Text('История заполнения: ')
    favorities_text = ft.Text('Фавориты: ')

    def text_name(e):
        name = text_input.value.strip()

        if name:
            text_hello.value = f"Hello, {name}"
            text_hello.color = ft.Colors.GREEN_900
            text_input.value = ""
            greeting_history.append(name)
            greeting_history[:] = greeting_history[-5:]
            greeting_text.value = 'История заполнения: \n' + "\n".join(greeting_history)
        else:
            text_hello.value = "Enter name, please!"
            text_hello.color = ft.Colors.RED_900


    def add_favorite(e):
        if greeting_history:
            last_name = greeting_history[-1]
            if last_name not in favorities:
                favorities.append(last_name)
            favorities_text.value = 'Фавориты: \n' + "\n".join(favorities)

        else:
            favorities_text.value = 'Фавориты: '

    favorite_btn = ft.ElevatedButton(icon=ft.Icons.HEART_BROKEN, on_click=add_favorite)

    text_hello = ft.Text("Hello", size=20)
    text_input = ft.TextField(label="Введите имя", on_submit=text_name, expand=True)
    btn = ft.ElevatedButton("send", on_click=text_name)

    def thememode(e):
        if page.theme_mode == ft.ThemeMode.LIGHT:
            page.theme_mode = ft.ThemeMode.DARK
        else:
            page.theme_mode = ft.ThemeMode.LIGHT

    theme_btn = ft.IconButton(icon=ft.Icons.BRIGHTNESS_7, on_click=thememode)

    def clear_history(e):
        greeting_history.clear()
        greeting_text.value = "История приветствия:"
        

    clear_btn = ft.IconButton(icon=ft.Icons.DELETE, on_click=clear_history)

    main_object = ft.Row([text_input, btn, clear_btn])

    history_row = ft.Row(
        controls=[favorities_text, favorite_btn],
        alignment=ft.MainAxisAlignment.START,
        vertical_alignment=ft.CrossAxisAlignment.START,
    )

    page.add(text_hello, main_object, theme_btn, history_row, greeting_text)


ft.app(target=main, view=ft.AppView.WEB_BROWSER)