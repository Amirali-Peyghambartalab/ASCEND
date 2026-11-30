import asyncio
import os
import flet as ft

TEST_ON_PC = True
LOGO = "logo.png"
WORDMARK = "wordmark.png"
BG_FILE = "mountain.jpg"
SHOW_SPLASH = True
CARD = "#121823"

def fa(n):
    return str(n).translate(str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹"))

TASKS = [
    {"title": "مطالعه زبان انگلیسی", "min": 30, "cat": "یادگیری", "done": True},
    {"title": "تمرین ورزشی", "min": 60, "cat": "سلامتی", "done": True},
    {"title": "کار روی پروژه", "min": 90, "cat": "کار", "done": True},
    {"title": "مطالعه کتاب", "min": 45, "cat": "رشد فردی", "done": False},
]

def build_home(page: ft.Page):

    # ═══ ۱) اجزای مشترک ═══

    def page_header(title, icon=""):
        """نوار بالای صفحه‌های غیر از خانه: عنوان + دکمه بازگشت"""
        return ft.Row(
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text(icon, size=18, color="grey") if icon else ft.Container(),
                ft.Text(title, size=18, weight=ft.FontWeight.BOLD, color="white"),
                ft.Container(expand=True),
                ft.Container(ft.Text("→", size=22, color="white"),
                             on_click=lambda e: show("home"), padding=4),
            ],
        )

    def quick_button(symbol, label, route):
        return ft.Container(
            expand=True, bgcolor=CARD, border_radius=16, padding=12,
            on_click=lambda e, r=route: show(r),
            content=ft.Column(
                spacing=6, horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[ft.Text(symbol, size=22, color="white"),
                          ft.Text(label, size=11, color="grey")],
            ),
        )

    def nav_item(symbol,label,route,active=False):
        c="white" if active else "grey"
        if route== "profile":
            icon = ft.Image(src="profile.png" , width=24,height=24,
                            color=c,color_blend_mode=ft.BlendMode.SRC_IN)
        else:
            icon=ft.Text(symbol,size=20,color=c)
            return ft.Container(
                on_click=lambda e, r=route:show(r),
                content=ft.Column(
                    spacing=2, horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[icon,ft.Text(label,size=11,color=c)],
                ),
            )



    # ═══ ۲) صفحه‌ها — هر کدام یک تابع که یک Column برمی‌گرداند ═══

    def screen_home():
        count_text = ft.Text("", size=14, color="white")
        ring = ft.ProgressRing(value=0, width=64, height=64, stroke_width=5,
                               color="#dfe7f3", bgcolor="#232c3b")

        def set_progress():
            done = sum(1 for t in TASKS if t["done"])
            count_text.value = f"{fa(done)}/{fa(len(TASKS))}"
            ring.value = done / len(TASKS) if TASKS else 0

        def task_card(t):
            title = ft.Text(t["title"], size=15,
                            color="grey" if t["done"] else "white")

            def on_change(e):
                t["done"] = e.control.value
                title.color = "grey" if t["done"] else "white"
                set_progress()
                page.update()

            return ft.Container(
                bgcolor=CARD, border_radius=16, padding=12,
                content=ft.Row(
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text(t["cat"], size=12, color="grey"),
                        ft.Container(expand=True),
                        ft.Column(spacing=2, controls=[
                            title,
                            ft.Text(f"{fa(t['min'])} دقیقه", size=12, color="grey"),
                        ]),
                        ft.Checkbox(value=t["done"], on_change=on_change),
                    ],
                ),
            )

        header = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.START,
            controls=[
                ft.Container(ft.Text("⚙", size=22, color="grey"),
                             on_click=lambda e: show("profile"), padding=4),
                ft.Column(
                    spacing=2,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Image(src="logo.png", width=44, height=44),
                        ft.Image(src="wordmark.png", width=86, height=9),
                    ],
                ),
            ],
        )

        ring_box = ft.Stack(width=64, height=64, controls=[
            ring,
            ft.Container(width=64, height=64, alignment=ft.Alignment(0, 0),
                         content=count_text),
        ])

        progress_card = ft.Container(
            bgcolor=CARD, border_radius=18, padding=16,
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Column(spacing=2, controls=[
                        ft.Text("وظایف امروز", size=16,
                                weight=ft.FontWeight.BOLD, color="white"),
                        ft.Text("در حال پیشرفت", size=12, color="grey"),
                    ]),
                    ring_box,
                ],
            ),
        )

        list_title = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[
                ft.Text("کارهای امروز", size=16,
                        weight=ft.FontWeight.BOLD, color="white"),
                ft.Container(ft.Text("مشاهده همه", size=12, color="grey"),
                             on_click=lambda e: show("planner")),
            ],
        )

        return ft.Column(
            expand=True, spacing=14, scroll=ft.ScrollMode.AUTO,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                header,
                ft.Text("صبح بخیر", size=26, weight=ft.FontWeight.BOLD, color="white"),
                ft.Text("هر قدم کوچک، تو را به هدف بزرگ‌تر نزدیک‌تر می‌کند.",
                        size=13, color="grey"),
                progress_card,
                ft.Row(spacing=10, controls=[
                    quick_button("▤", "یادداشتها", "notes"),
                    quick_button("▥", "آمار و پیشرفت", "stats"),
                    quick_button("◎", "اهداف", "goals"),
                    quick_button("▦", "برنامه روزانه", "planner"),
                ]),
                list_title,
                *[task_card(t) for t in TASKS],
            ],
        )

    def screen_soon(title, icon):
        """صفحه‌ی موقت برای جاهایی که هنوز ساخته نشده — قدم‌های بعدی جایگزینش می‌کنن"""
        return ft.Column(
            expand=True, spacing=14, scroll=ft.ScrollMode.AUTO,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                page_header(title, icon),
                ft.Text("این صفحه در قدم‌های بعدی ساخته می‌شود 👨‍💻",
                        size=14, color="grey"),
            ],
        )

    # ═══ ۳) روتر ═══

    SCREENS = {
        "home":    screen_home,
        "notes":   lambda: screen_soon("یادداشتها", "▤"),
        "stats":   lambda: screen_soon("آمار و پیشرفت", "▥"),
        "goals":   lambda: screen_soon("اهداف", "◎"),
        "planner": lambda: screen_soon("برنامه روزانه", "▦"),
        "profile": lambda: screen_soon("پروفایل", "☺"),
    }

    def show(route):
        body.content = SCREENS[route]()   # فقط محتوای وسط عوض میشه
        nav.content = build_nav(route)    # آیتم active در نوار پایین عوض میشه
        page.update()

    # ═══ ۴) ساخت دو ستون ثابت (فقط یک‌بار) ═══

    body = ft.Container(expand=True, padding=20, content=screen_home())

    def build_nav(active):
        return ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_AROUND,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                nav_item("☺", "پروفایل", "profile", active == "profile"),
                nav_item("▥", "آمار", "stats", active == "stats"),
                plus,
                nav_item("◎", "اهداف", "goals", active == "goals"),
                nav_item("⌂", "خانه", "home", active == "home"),
            ],
        )

    plus = ft.Container(
        width=56, height=56, border_radius=28, bgcolor="#1a2230",
        alignment=ft.Alignment(0, 0),
        content=ft.Text("+", size=30, color="white"),
    )

    nav = ft.Container(bgcolor="#0d121b", padding=12, content=build_nav("home"))

    page.add(ft.SafeArea(expand=True, content=ft.Column(
        expand=True, spacing=0, controls=[body, nav])))
    page.update()

async def main(Page: ft.Page):
    Page.title = "ASCEND"
    Page.rtl = True
    Page.bgcolor = "#05070b"
    Page.padding = 0

    Page.fonts= {
        "IRANSans" :"IRANSans.ttf",
        "IRANSans" :"IRANSansLight.ttf",
        "IRANSans" : "IRANSansBold.ttf",
    }
    Page.theme=ft.Theme(font_family="IRANSans")

    if TEST_ON_PC:
        Page.window.width = 390
        Page.window.height = 844

    if not SHOW_SPLASH:
        Page.bgcolor = "#0a0e16"
        build_home(Page)
        return

    bar = ft.ProgressBar(width=180, value=0, color="#cfd8e6", bgcolor="#232c3b")

    front = ft.Column(
        left=0, top=0, right=0, bottom=0, spacing=0,
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Image(src=LOGO, width=210, height=210),
            ft.Container(offset=ft.Offset(0, -0.4),
                         content=ft.Image(src=WORDMARK, width=250, height=33)),
            ft.Text("Better Plans", size=14, color="grey"),
            ft.Text("Higher Results", size=14, color="grey"),
            ft.Container(height=180),
        ])

    bottom = ft.Column(left=0, right=0, bottom=50,
                       horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                       controls=[ft.Text(" ... Loading", size=12, color="grey"), bar])

    layers = [ft.Container(
        left=0, top=0, right=0, bottom=0,
        gradient=ft.LinearGradient(begin=ft.Alignment(0, -1), end=ft.Alignment(0, 1),
                                   colors=["#1b2433", "#05070b"]))]

    here = os.path.dirname(os.path.abspath(__file__))
    if os.path.exists(os.path.join(here, "assets", BG_FILE)):
        layers.append(ft.Image(src=BG_FILE, left=0, top=0, right=0, bottom=0, fit="cover"))
        layers.append(ft.Container(left=0, top=0, right=0, bottom=0, bgcolor="#9905070b"))
    layers.append(front)
    layers.append(bottom)

    Page.add(ft.Stack(expand=True, controls=layers))
    Page.update()

    for i in range(21):
        bar.value = i / 20
        Page.update()
        await asyncio.sleep(0.1)

    Page.clean()
    Page.bgcolor = "#0a0e16"
    build_home(Page)
    Page.update()

ft.run(main, assets_dir="assets")