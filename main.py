import flet as ft

def main(page:ft.Page):
    # Configurar app
    page.title = "App ToDo"
    page.fonts = {
        "Poppins": r"D:\Flet + SQLite + POO\Youtube Interface\fonts\Poppins-Light.ttf"
    }
    page.padding = 0
    page.theme = ft.Theme(font_family="Poppins")
    page.bgcolor = "red"

    view = ft.Column(
        scroll="hidden"
    )

    def hover_btn(e):
        e.control.scale = 1.2 if e.data == "true" else 1
        e.control.update()

    def add_task(e):
        text = (input_task.value or "").strip()
        if not text:
            return
        
        task = create_task_container(text)
        view.controls.append(task)

        input_task.value = ""
        page.update()

    def editar_task(e):
        # data do botão EDIT é o controle Text da task
        text_ctrl: ft.Text = e.control.data

        # campo com o texto atual
        texto_novo = ft.CupertinoTextField(
            value=text_ctrl.value,   # 👈 pega o value do Text, não o controle inteiro
            color="white",
            bgcolor="transparent",
            border=ft.border.all(
                width=1,
                color=ft.Colors.with_opacity(color="white", opacity=.5)
            )
        )

        def salvar_edicao(e):
            # aqui você atualiza o Text original
            text_ctrl.value = texto_novo.value
            page.close(editar_modal)
            page.update()

        editar_modal = ft.AlertDialog(
            modal=True,
            bgcolor="#141827",
            content=ft.Column(
                alignment="center",
                horizontal_alignment="center",
                controls=[
                    ft.Text(
                        "Editando task",
                        color="white",
                        weight="w500",
                        size=24
                    ),
                    texto_novo,
                    ft.Row(
                        alignment="center",
                        controls=[
                            ft.ElevatedButton(
                                height=50,
                                text="Salvar edição",
                                style=ft.ButtonStyle(
                                    shape=ft.RoundedRectangleBorder(radius=5)
                                ),
                                bgcolor="#24273f",
                                color="white",
                                on_click=salvar_edicao,   # 👈 chama a função certa
                            ),
                            ft.ElevatedButton(
                                height=50,
                                text="Cancelar",
                                style=ft.ButtonStyle(
                                    shape=ft.RoundedRectangleBorder(radius=5)
                                ),
                                bgcolor="#553c3c",
                                on_click=lambda ev: page.close(editar_modal),
                                color="white"
                            ),
                        ]
                    )
                ]
            )
        )

        page.open(editar_modal)
        
    def deletar_task(e):
        # aqui data é o Container inteiro da task
        task_cntrl = e.control.data
        view.controls.remove(task_cntrl)
        page.update()

    def create_task_container(text: str):
        # Controle do texto da task
        text_ctrl = ft.Text(
            value=text,
            color="white",
            size=20,
            max_lines=5,
            no_wrap=False,
        )

        # Cria o row vazio primeiro
        row = ft.Row(controls=[])

        # Cria o container que vai ser a "task"
        container_cntrl = ft.Container(
            bgcolor="#24273f",
            col=12,
            border_radius=20,
            padding=ft.padding.only(left=20, right=20, top=10, bottom=10),
            content=row,
        )

        # botão de editar — aqui data é o Text, NÃO o value
        edit_btn = ft.IconButton(
            icon=ft.Icons.EDIT,
            icon_color="#3c554b",
            on_click=editar_task,
            data=text_ctrl,      # <<< passa o controle Text inteiro
        )

        # botão de deletar — aqui data é o Container da task
        delete_btn = ft.IconButton(
            icon=ft.Icons.DELETE,
            icon_color="#553c3c",
            data=container_cntrl,  # <<< passa o Container
            on_click=deletar_task,
        )

        # agora montamos os controls do Row na ordem certa
        row.controls.extend([
            ft.CupertinoCheckbox(
                shape=ft.CircleBorder(),
                scale=2,
                fill_color="#24273f",
                focus_color="transparent",
            ),
            text_ctrl,
            ft.Container(expand=True),
            edit_btn,
            delete_btn,
        ])

        return container_cntrl

    input_task = ft.TextField(
        border_color="transparent",
        hint_text="O que precisa hoje?",
        hint_style=ft.TextStyle(color=ft.Colors.with_opacity(color="white", opacity=0.4)),
        content_padding=0,
        cursor_color=ft.Colors.with_opacity(color="white", opacity=0.4),
        color=ft.Colors.with_opacity(color="white", opacity=0.4),
        expand=True,
        multiline=True,
    )


    container_main = ft.Container(
        expand=True,
        padding=20,
        alignment=ft.alignment.center,
        gradient=ft.LinearGradient(
            begin=ft.alignment.top_left,
            end=ft.alignment.bottom_right,
            colors=["#101d3f","#141827","#161a29","#191e43","#281b50","#3c185b"]
        ),
        content=ft.Column(
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Icon(
                            name=ft.Icons.MENU,
                            color=ft.Colors.with_opacity(color="white",opacity=0.7)
                        ),
                        ft.Column(
                            horizontal_alignment="center",
                            controls=[
                                ft.Text(
                                    "Hi, Miguel",
                                    color=ft.Colors.with_opacity(color="white",opacity=.7)
                                ),
                                ft.Text(
                                    value="Monday, 28",
                                    color=ft.Colors.with_opacity(color="white",opacity=1),
                                    weight="w500",
                                    size=24,
                                )
                            ]
                        ),
                        ft.Container(
                            width=70,
                            height=70,
                            border_radius=360,
                            bgcolor="#141827",
                            content=ft.Icon(
                                name="PERSON",
                                color="white",
                                size=32
                            )
                        ),
                    ]
                ),
                ft.Container(
                    height=30,
                ),
                ft.ResponsiveRow(
                    controls=[
                        ft.Container(
                            col=12,
                            height=65,
                            expand=True,
                            bgcolor="#2a3244",
                            border_radius=20,
                            padding=20,
                            alignment=ft.alignment.center,
                            content=ft.Row(
                                controls=[
                                    ft.Icon(
                                        name="SEARCH",
                                        color=ft.Colors.with_opacity(color="white",opacity=.4)
                                    ),
                                    ft.TextField(
                                        border_color="transparent",
                                        hint_text="Pesquisar",
                                        hint_style=ft.TextStyle(color=ft.Colors.with_opacity(color="white",opacity=0.4)),
                                        content_padding=0,
                                        expand=True,
                                        cursor_color=ft.Colors.with_opacity(color="white",opacity=0.4),
                                        color=ft.Colors.with_opacity(color="white",opacity=0.4),
                                    )
                                ]
                            )
                        ),
                        ft.Container(
                            height=30
                        ),
                        ft.Text(
                            value="Task",
                            color="white",
                            weight="w400",
                            size=24
                        ),
                        ft.Container(
                            height=30
                        ),
                        ft.Container(
                            col=12,
                            height=50,
                            border_radius=20,
                            padding=10,
                            bgcolor="#24273f",
                            content=ft.Row(
                                controls=[
                                    input_task
                                ]
                            )
                        ),
                        ft.Container(
                            height=10
                        ),
                        ft.Divider(
                            height=4,
                            color=ft.Colors.with_opacity(color="white",opacity=.3)
                        ),
                        view
                    ]
                )
            ]
        )
    )

    floating_btn = ft.FloatingActionButton(
        shape=ft.CircleBorder(),
        content=ft.Container(
            expand=True,
            gradient=ft.LinearGradient(
                begin=ft.alignment.top_left,
                end=ft.alignment.bottom_right,
                colors=["#4930b8","#581fa2","#3e2175"]
            ),
            border_radius=20,
            alignment=ft.alignment.center,
            content=ft.Icon(
                name="ADD",
                color="white"
            ),
            on_hover=hover_btn
        ),
        elevation=100,
        on_click=add_task,
        animate_scale=ft.Animation(duration=1000,curve=ft.AnimationCurve.BOUNCE_IN)
    )

    page.add(
        container_main,
        floating_btn
    )

ft.app(target=main)