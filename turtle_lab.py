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
        self.fill_color = "#00f2fe"
        self.pen_width = 2
        self.lines = []
        self.dots = []
        self.filling = False
        self.poly_points = []

    def forward(self, dist):
        rad = math.radians(self.angle)
        nx = self.x + dist * math.cos(rad)
        ny = self.y + dist * math.sin(rad)
        if self.pen:
            self.lines.append((self.x, self.y, nx, ny, self.pen_color, self.pen_width))
        if self.filling:
            self.poly_points.append((nx, ny))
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
        if isinstance(x, (tuple, list)):
            x, y = x
        if self.pen:
            self.lines.append((self.x, self.y, float(x), float(y), self.pen_color, self.pen_width))
        if self.filling:
            self.poly_points.append((float(x), float(y)))
        self.x, self.y = float(x), float(y)

    setpos = goto
    setposition = goto

    def setx(self, x):
        self.goto(x, self.y)

    def sety(self, y):
        self.goto(self.x, y)

    def setheading(self, to_angle):
        self.angle = float(to_angle)

    seth = setheading

    def home(self):
        self.goto(0, 0)
        self.setheading(0)

    def color(self, *args):
        if len(args) == 1:
            self.pen_color = args[0]
            self.fill_color = args[0]
        elif len(args) >= 2:
            self.pen_color = args[0]
            self.fill_color = args[1]

    pencolor = color

    def fillcolor(self, *args):
        if args:
            self.fill_color = args[0]

    def begin_fill(self):
        self.filling = True
        self.poly_points = [(self.x, self.y)]

    def end_fill(self):
        self.filling = False

    def pensize(self, w):
        self.pen_width = w

    width = pensize

    def dot(self, size=5, *color):
        c = color[0] if color else self.pen_color
        self.dots.append((self.x, self.y, size / 2, c))

    def circle(self, radius, extent=360, steps=48):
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

    st = showturtle

    def done(self):
        pass

    mainloop = done
    exitonclick = done

def render_turtle_lab():
    st.subheader("مختبر الرسوم الهندسية الشامل (Python Turtle Studio)")
    st.write("يدعم جميع أوامر وأساليب `turtle` (سواء عبر `turtle.forward` مباشرة أو عبر كائن `t = turtle.Turtle()`).")

    presets = {
        "نجمة هندسية (أسلوب مباشر turtle.forward)": "import turtle\nfor i in range(36):\n    turtle.forward(200)\n    turtle.left(170)\nturtle.done()",
        "شكل حلزوني ملون (Spiral)": "import turtle\nt = turtle.Turtle()\ncolors = ['#00f2fe', '#a855f7', '#38bdf8', '#f43f5e']\nfor i in range(60):\n    t.color(colors[i % 4])\n    t.forward(i * 3)\n    t.right(91)",
        "وردة هندسية بالدوائر (Spirograph)": "import turtle\nt = turtle.Turtle()\nfor i in range(18):\n    t.color('#00f2fe' if i % 2 == 0 else '#a855f7')\n    t.circle(60)\n    t.left(20)"
    }

    choice = st.selectbox("اختر مثالاً للتجربة أو اكتب أي كود رسم بحرية:", list(presets.keys()))
    col_code, col_canvas = st.columns([1.1, 0.9])

    with col_code:
        st.markdown("<div class='terminal-header'>🐢 turtle_draw.py</div>", unsafe_allow_html=True)
        code_txt = st.text_area("كود الرسم:", value=presets[choice], height=250, label_visibility="collapsed")
        st.button("🎨 رسم الشكل الآن (Draw)", use_container_width=True)

    with col_canvas:
        st.markdown("<div class='terminal-header'>🖼️ Turtle Canvas (لوحة الرسم)</div>", unsafe_allow_html=True)
        fake_turtle = types.ModuleType("turtle")
        default_t = VirtualTurtle()
        active_turtles = [default_t]

        def create_turtle():
            vt = VirtualTurtle()
            active_turtles.append(vt)
            return vt

        fake_turtle.Turtle = create_turtle
        fake_turtle.Pen = create_turtle
        fake_turtle.Screen = lambda: default_t
        fake_turtle.bgcolor = lambda *a: None
        fake_turtle.title = lambda *a: None

        # ربط جميع الدوال بالاستدعاء المباشر مثل turtle.forward()
        for attr in dir(default_t):
            if not attr.startswith("_"):
                setattr(fake_turtle, attr, getattr(default_t, attr))

        old_mod = sys.modules.get("turtle")
        sys.modules["turtle"] = fake_turtle
        try:
            exec(code_txt, {"turtle": fake_turtle})
            svg_elems = []
            for vt in active_turtles:
                for x1, y1, x2, y2, col, w in vt.lines:
                    sx1, sy1 = 220 + x1, 175 - y1
                    sx2, sy2 = 220 + x2, 175 - y2
                    svg_elems.append(f"<line x1='{sx1}' y1='{sy1}' x2='{sx2}' y2='{sy2}' stroke='{col}' stroke-width='{w}' stroke-linecap='round'/>")
                for dx, dy, r, col in vt.dots:
                    svg_elems.append(f"<circle cx='{220 + dx}' cy='{175 - dy}' r='{r}' fill='{col}'/>")

            svg_html = (
                "<div style='background:#040b1a; border:1px solid #0284c7; border-radius:0 0 8px 8px; display:flex; justify-content:center; align-items:center;'>"
                f"<svg width='100%' height='330' viewBox='0 0 440 350'>{''.join(svg_elems)}</svg>"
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
