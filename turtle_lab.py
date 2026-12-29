import sys
import math
import types
import streamlit as st

class VirtualTurtle:
    def __init__(self):
        self.x, self.y = 0.0, 0.0
        self.angle = 0.0
        self.pen = True
        self.pen_color = "#00f2fe"
        self.pen_width = 2
        self.lines = []

    def forward(self, dist):
        rad = math.radians(self.angle)
        nx = self.x + dist * math.cos(rad)
        ny = self.y + dist * math.sin(rad)
        if self.pen:
            self.lines.append((self.x, self.y, nx, ny, self.pen_color, self.pen_width))
        self.x, self.y = nx, ny

    fd = forward

    def backward(self, dist):
        self.forward(-dist)

    bk = backward
    back = backward

    def right(self, deg):
        self.angle -= deg

    rt = right

    def left(self, deg):
        self.angle += deg

    lt = left

    def penup(self):
        self.pen = False

    pu = penup
    up = penup

    def pendown(self):
        self.pen = True

    pd = pendown
    down = pendown

    def goto(self, x, y=None):
        if isinstance(x, tuple):
            x, y = x
        if self.pen:
            self.lines.append((self.x, self.y, float(x), float(y), self.pen_color, self.pen_width))
        self.x, self.y = float(x), float(y)

    setpos = goto
    setposition = goto

    def color(self, *args):
        if args:
            self.pen_color = args[0]

    pencolor = color

    def pensize(self, w):
        self.pen_width = w

    width = pensize

    def circle(self, radius, extent=360, steps=36):
        step_angle = extent / steps
        step_len = 2 * math.pi * abs(radius) * (abs(extent) / 360) / steps
        for _ in range(steps):
            self.forward(step_len)
            if radius > 0:
                self.left(step_angle)
            else:
                self.right(step_angle)

    def speed(self, s=0):
        pass

    def hideturtle(self):
        pass

    ht = hideturtle

    def showturtle(self):
        pass

def render_turtle_lab():
    st.subheader("مختبر الرسوم الهندسية (Python Turtle Graphics Lab)")
    st.write("اكتب كود بايثون القياسي باستخدام مكتبة `turtle` وشاهد الرسم الهندسي مباشرة على الشاشة.")

    presets = {
        "شكل حلزوني ملون (Spiral)": "import turtle\nt = turtle.Turtle()\ncolors = ['#00f2fe', '#a855f7', '#38bdf8', '#f43f5e']\nfor i in range(60):\n    t.color(colors[i % 4])\n    t.forward(i * 3)\n    t.right(91)",
        "نجمة هندسية متداخلة (Star)": "import turtle\nt = turtle.Turtle()\nt.color('#00f2fe')\nt.pensize(2)\nfor i in range(36):\n    t.forward(150)\n    t.right(170)",
        "مربع ودائرة (Shapes)": "import turtle\nt = turtle.Turtle()\nt.color('#00f2fe')\nfor _ in range(4):\n    t.forward(100)\n    t.left(90)\nt.penup()\nt.goto(50, 20)\nt.pendown()\nt.color('#a855f7')\nt.circle(30)"
    }

    choice = st.selectbox("اختر مثالاً جاهزاً للتجربة أو عدّل الكود بحرية:", list(presets.keys()))
    col_code, col_canvas = st.columns([1.1, 0.9])

    with col_code:
        st.markdown("<div class='terminal-header'>🐢 turtle_draw.py</div>", unsafe_allow_html=True)
        code_txt = st.text_area("كود الرسم:", value=presets[choice], height=250, label_visibility="collapsed")
        st.button("🎨 رسم الشكل الآن (Draw)", use_container_width=True)

    with col_canvas:
        st.markdown("<div class='terminal-header'>🖼️ Turtle Canvas (لوحة الرسم)</div>", unsafe_allow_html=True)
        fake_turtle = types.ModuleType("turtle")
        active_turtles = []

        def create_turtle():
            vt = VirtualTurtle()
            active_turtles.append(vt)
            return vt

        fake_turtle.Turtle = create_turtle
        fake_turtle.Screen = lambda: None

        old_mod = sys.modules.get("turtle")
        sys.modules["turtle"] = fake_turtle
        try:
            exec(code_txt, {"turtle": fake_turtle})
            svg_lines = []
            for vt in active_turtles:
                for x1, y1, x2, y2, col, w in vt.lines:
                    sx1, sy1 = 200 + x1, 160 - y1
                    sx2, sy2 = 200 + x2, 160 - y2
                    svg_lines.append(f"<line x1='{sx1}' y1='{sy1}' x2='{sx2}' y2='{sy2}' stroke='{col}' stroke-width='{w}' stroke-linecap='round'/>")

            svg_html = (
                "<div style='background:#040b1a; border:1px solid #0284c7; border-radius:0 0 8px 8px; display:flex; justify-content:center; align-items:center;'>"
                f"<svg width='100%' height='310' viewBox='0 0 400 320'>{''.join(svg_lines)}</svg>"
                "</div>"
            )
            st.markdown(svg_html, unsafe_allow_html=True)
        except Exception as e:
            st.error(f"خطأ في كود الرسم:\n{e}")
        finally:
            if old_mod is not None:
                sys.modules["turtle"] = old_mod
            else:
                sys.modules.pop("turtle", None)
