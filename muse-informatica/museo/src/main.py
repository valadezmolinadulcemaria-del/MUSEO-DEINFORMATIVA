# ...existing code...
import flet as ft
import time
import threading

def main(page: ft.Page):
    # Configuración del modo kiosco para museo
    page.title = "Museo de Informática - Dos Grandes Avances"
    page.theme_mode = ft.ThemeMode.DARK
    page.window_full_screen = True
    page.window_resizable = False
    page.padding = 0
    page.bgcolor = ft.Colors.BLUE_GREY_900

    # Variables de estado
    current_view = "main"  # "main", "internet", "ia"
    
    # Datos de los dos grandes avances
    avances = {
        "internet": {
            "titulo": "LA REVOLUCIÓN DE INTERNET",
            "subtitulo": "De ARPANET a la World Wide Web",
            "color": ft.Colors.CYAN_700,
            "color_light": ft.Colors.CYAN_200,
            "icono": ft.Icons.PUBLIC,
            "timeline": [
                {"año": "1969", "evento": "Nace ARPANET", "detalle": "Primera red de conmutación de paquetes"},
                {"año": "1971", "evento": "Primer email", "detalle": "Ray Tomlinson envía el primer correo electrónico"},
                {"año": "1983", "evento": "TCP/IP", "detalle": "Protocolo que permite la interconexión global"},
                {"año": "1991", "evento": "World Wide Web", "detalle": "Tim Berners-Lee crea la web en el CERN"},
                {"año": "1998", "evento": "Google", "detalle": "Revoluciona la forma de buscar información"},
                {"año": "2004", "evento": "Web 2.0", "detalle": "Nacen las redes sociales y contenido colaborativo"}
            ],
            "estadisticas": [
                {"valor": "5.3B", "label": "Usuarios Internet"},
                {"valor": "1.8B", "label": "Sitios Web"},
                {"valor": "333B", "label": "Emails/día"},
                {"valor": "4.7B", "label": "Redes Sociales"}
            ],
            "exhibiciones": [
                "Router original de ARPANET",
                "Primer servidor web del CERN",
                "Módem de 56k vs Fibra Óptica",
                "Evolución de navegadores web"
            ]
        },
        "ia": {
            "titulo": "INTELIGENCIA ARTIFICIAL",
            "subtitulo": "De los primeros algoritmos al Machine Learning",
            "color": ft.Colors.PURPLE_700,
            "color_light": ft.Colors.PURPLE_200,
            "icono": ft.Icons.SMARTPHONE,
            "timeline": [
                {"año": "1950", "evento": "Test de Turing", "detalle": "Alan Turing define inteligencia artificial"},
                {"año": "1956", "evento": "Nace la IA", "detalle": "Conferencia de Dartmouth acuña el término"},
                {"año": "1997", "evento": "Deep Blue vs Kaspárov", "detalle": "Primera computadora que vence a un campeón mundial de ajedrez"},
                {"año": "2011", "evento": "Watson gana Jeopardy!", "detalle": "Sistema que entiende lenguaje natural"},
                {"año": "2016", "evento": "AlphaGo", "detalle": "Derrota al campeón mundial de Go"},
                {"año": "2022", "evento": "ChatGPT", "detalle": "Revolución en procesamiento de lenguaje natural"}
            ],
            "estadisticas": [
                {"valor": "90%", "label": "Datos mundiales\ncreados en 2 años"},
                {"valor": "37%", "label": "Empresas que\nusan IA"},
                {"valor": "300M", "label": "Trabajos afectados\npor IA"},
                {"valor": "$15.7T", "label": "Impacto económico\npara 2030"}
            ],
            "exhibiciones": [
                "Réplica de Deep Blue",
                "Demo en tiempo real de reconocimiento facial",
                "Evolución de chatbots: ELIZA a ChatGPT",
                "Robots autónomos interactivos"
            ]
        }
    }

    # Función para actualizar hora (segura con page.call_later)
    def update_time():
        while True:
            current_time = time.strftime("%H:%M:%S")
            def upd(ct=current_time):
                time_display.value = ct
                page.update()
            page.call_later(upd)
            time.sleep(1)

    # Navegación entre vistas
    def show_main_view(e=None):
        nonlocal current_view
        current_view = "main"
        page.controls.clear()
        page.add(main_layout)
        page.update()

    def show_internet_view(e=None):
        nonlocal current_view
        current_view = "internet"
        page.controls.clear()
        page.add(create_avance_layout("internet"))
        page.update()

    def show_ia_view(e=None):
        nonlocal current_view
        current_view = "ia"
        page.controls.clear()
        page.add(create_avance_layout("ia"))
        page.update()

    # Componentes compartidos
    time_display = ft.Text(
        value=time.strftime("%H:%M:%S"),
        size=18,
        color=ft.Colors.WHITE
    )

    # Header principal
    def create_header(titulo=None, subtitulo=None, color=None):
        if titulo:
            return ft.Container(
                content=ft.Row([
                    ft.IconButton(
                        icon=ft.Icons.ARROW_BACK,
                        icon_color=ft.Colors.WHITE,
                        on_click=show_main_view,
                        tooltip="Volver al menú principal"
                    ),
                    ft.Column([
                        ft.Text(titulo, size=24, weight=ft.FontWeight.BOLD),
                        ft.Text(subtitulo, size=14, color=ft.Colors.GREY_400),
                    ], expand=True),
                    time_display
                ]),
                bgcolor=color,
                padding=20,
            )
        else:
            return ft.Container(
                content=ft.Row([
                    ft.Icon(ft.Icons.COMPUTER, size=40, color=ft.Colors.CYAN_300),
                    ft.Column([
                        ft.Text("MUSEO DE INFORMÁTICA", size=28, weight=ft.FontWeight.BOLD),
                        ft.Text("Dos revoluciones que cambiaron el mundo", size=16, color=ft.Colors.GREY_400),
                    ]),
                    ft.Container(expand=True),
                    time_display
                ]),
                bgcolor=ft.Colors.BLUE_GREY_800,
                padding=20,
            )

    # Layout para cada avance
    def create_avance_layout(avance_key):
        avance = avances[avance_key]
        
        # Timeline
        timeline_items = []
        for item in avance["timeline"]:
            timeline_items.append(
                ft.Container(
                    content=ft.Column([
                        ft.Text(item["año"], size=16, weight=ft.FontWeight.BOLD, color=avance["color_light"]),
                        ft.Text(item["evento"], size=14, weight=ft.FontWeight.W_500),
                        ft.Text(item["detalle"], size=12, color=ft.Colors.GREY_400),
                    ]),
                    padding=10,
                    bgcolor=ft.Colors.BLUE_GREY_800,
                    border_radius=8,
                    margin=ft.margin.only(bottom=10)
                )
            )

        # Estadísticas
        stats_row = ft.Row([
            ft.Container(
                content=ft.Column([
                    ft.Text(stat["valor"], size=22, weight=ft.FontWeight.BOLD, color=avance["color_light"]),
                    ft.Text(stat["label"], size=12, text_align=ft.TextAlign.CENTER),
                ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                padding=15,
                bgcolor=ft.Colors.BLUE_GREY_800,
                border_radius=8,
                expand=True
            ) for stat in avance["estadisticas"]
        ], spacing=10)

        # Exhibiciones
        exhibiciones_col = ft.Column([
            ft.Container(
                content=ft.Row([
                    ft.Icon(ft.Icons.EXPLORE, color=avance["color_light"], size=20),
                    ft.Text(expo, size=14),
                ]),
                padding=10,
                bgcolor=ft.Colors.BLUE_GREY_800,
                border_radius=5,
                margin=ft.margin.only(bottom=5)
            ) for expo in avance["exhibiciones"]
        ])

        # Función para mostrar snackbar de demo (actualiza la UI)
        def show_demo(e=None):
            page.snack_bar.content = ft.Text(f"¡Iniciando experiencia interactiva: {avance['titulo']}!")
            page.snack_bar.open = True
            page.update()

        return ft.Column([
            create_header(avance["titulo"], avance["subtitulo"], avance["color"]),
            ft.Container(
                content=ft.Column([
                    # Timeline
                    ft.Text("LÍNEA DE TIEMPO", size=20, weight=ft.FontWeight.BOLD, color=avance["color_light"]),
                    ft.Container(
                        content=ft.Column(timeline_items),
                        height=300
                    ),
                    
                    ft.Divider(height=20),
                    
                    # Estadísticas
                    ft.Text("IMPACTO GLOBAL", size=20, weight=ft.FontWeight.BOLD, color=avance["color_light"]),
                    stats_row,
                    
                    ft.Divider(height=20),
                    
                    # Exhibiciones
                    ft.Text("EXHIBICIONES RELACIONADAS", size=20, weight=ft.FontWeight.BOLD, color=avance["color_light"]),
                    exhibiciones_col,
                    
                    # Demo interactiva
                    ft.Container(
                        content=ft.Column([
                            ft.Text("DEMO INTERACTIVA", size=20, weight=ft.FontWeight.BOLD, color=avance["color_light"]),
                            ft.ElevatedButton(
                                content=ft.Row([
                                    ft.Icon(ft.icons.PLAY_ARROW),
                                    ft.Text("Iniciar Experiencia Interactiva")
                                    ],
                                ),
                                style=ft.ButtonStyle(
                                    bgcolor=avance["color"],
                                    color=ft.colors.WHITE
                                ),
                                on_click=show_demo
                            )
                        ]),
                        padding=20,
                        bgcolor=ft.Colors.BLUE_GREY_800,
                        border_radius=10,
                        margin=ft.margin.only(top=20)
                    )
                ]),
                padding=30,
                expand=True
            )
        ])

    # Layout principal con los dos avances
    main_header = create_header()

    # Tarjetas de los dos avances principales
    avance_internet = ft.Card(
        content=ft.Container(
            content=ft.Column([
                ft.Icon(ft.Icons.PUBLIC, size=80, color=ft.Colors.CYAN_300),
                ft.Text("LA REVOLUCIÓN", size=18, weight=ft.FontWeight.BOLD),
                ft.Text("DE INTERNET", size=24, weight=ft.FontWeight.BOLD, color=ft.Colors.CYAN_300),
                ft.Text("1969 - Actualidad", size=14, color=ft.Colors.GREY_400),
                ft.Divider(height=20),
                ft.Text("• ARPANET → World Wide Web\n• Comunicación global instantánea\n• 5.3 mil millones de usuarios", 
                    size=14, text_align=ft.TextAlign.CENTER),
                ft.Container(height=20),
                ft.ElevatedButton(
                    "EXPLORAR ESTE AVANCE",
                    icon=ft.Icons.EXPLORE,
                    style=ft.ButtonStyle(
                        bgcolor=ft.Colors.CYAN_700,
                        color=ft.Colors.WHITE
                    ),
                    on_click=show_internet_view
                )
            ], 
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=10
            ),
            padding=30,
            width=400,
            height=500,
            alignment=ft.alignment.center,
        ),
        elevation=15,
        margin=20
    )

    avance_ia = ft.Card(
        content=ft.Container(
            content=ft.Column([
                ft.Icon(ft.Icons.SMARTPHONE, size=80, color=ft.Colors.PURPLE_300),
                ft.Text("INTELIGENCIA", size=18, weight=ft.FontWeight.BOLD),
                ft.Text("ARTIFICIAL", size=24, weight=ft.FontWeight.BOLD, color=ft.Colors.PURPLE_300),
                ft.Text("1950 - Actualidad", size=14, color=ft.Colors.GREY_400),
                ft.Divider(height=20),
                ft.Text("• Test de Turing → ChatGPT\n• Machine Learning profundo\n• Transformando todas las industrias", 
                    size=14, text_align=ft.TextAlign.CENTER),
                ft.Container(height=20),
                ft.ElevatedButton(
                    "EXPLORAR ESTE AVANCE",
                    icon=ft.Icons.EXPLORE,
                    style=ft.ButtonStyle(
                        bgcolor=ft.Colors.PURPLE_700,
                        color=ft.Colors.WHITE
                    ),
                    on_click=show_ia_view
                )
            ], 
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=10
            ),
            padding=30,
            width=400,
            height=500,
            alignment=ft.alignment.center,
        ),
        elevation=15,
        margin=20
    )

    # Layout principal
    main_layout = ft.Column([
        main_header,
        ft.Container(
            content=ft.Column([
                ft.Text(
                    "SELECCIONE UN AVANCE TECNOLÓGICO PARA EXPLORAR",
                    size=22,
                    weight=ft.FontWeight.BOLD,
                    text_align=ft.TextAlign.CENTER,
                    color=ft.Colors.WHITE
                ),
                ft.Divider(height=30),
                ft.Row(
                    [avance_internet, avance_ia],
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=50
                ),
                ft.Container(height=30),
                ft.Text(
                    "Cada avance incluye línea de tiempo, estadísticas globales, \nexhibiciones relacionadas y demos interactivas",
                    size=16,
                    text_align=ft.TextAlign.CENTER,
                    color=ft.Colors.GREY_400
                )
            ]),
            padding=40,
            alignment=ft.alignment.center,
            expand=True
        )
    ])

    # Snackbar para demos
    page.snack_bar = ft.SnackBar(
        content=ft.Text("¡Iniciando experiencia interactiva! Siga las instrucciones en pantalla."),
        action="OK"
    )

    # Botón de salida oculto
    exit_btn = ft.FloatingActionButton(
        icon=ft.Icons.LOGOUT,
        bgcolor=ft.Colors.RED_700,
        on_click=lambda _: page.window_close(),
        visible=False
    )

    # Inicializar con vista principal
    page.add(main_layout)
    page.overlay.append(exit_btn)

    # Atajo de teclado
    def on_keyboard(e: ft.KeyboardEvent):
        if e.ctrl and e.key == "q":
            exit_btn.visible = not exit_btn.visible
            page.update()
        elif e.key == "Escape":
            show_main_view()

    page.on_keyboard_event = on_keyboard

    # Iniciar actualización de hora en hilo seguro
    time_thread = threading.Thread(target=update_time, daemon=True)
    time_thread.start()

if __name__ == "__main__":
    ft.app(target=main)
# ...existing code...