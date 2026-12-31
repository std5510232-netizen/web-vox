import ast
import re
import time
import html
import streamlit as st

ALLOWED_MODULES = {
    "math", "random", "statistics", "datetime", "time",
    "json", "re", "numpy", "np", "collections", "itertools", "functools"
}

SAFE_BUILTINS = {
    "abs": abs, "all": all, "any": any, "bin": bin, "bool": bool,
    "chr": chr, "dict": dict, "divmod": divmod, "enumerate": enumerate,
    "filter": filter, "float": float, "format": format, "frozenset": frozenset,
    "hex": hex, "int": int, "isinstance": isinstance, "len": len,
    "list": list, "map": map, "max": max, "min": min, "oct": oct,
    "ord": ord, "pow": pow, "print": print, "range": range,
    "repr": repr, "reversed": reversed, "round": round, "set": set,
    "slice": slice, "sorted": sorted, "str": str, "sum": sum,
    "tuple": tuple, "type": type, "zip": zip, "Exception": Exception,
    "ValueError": ValueError, "TypeError": TypeError, "ZeroDivisionError": ZeroDivisionError,
    "IndexError": IndexError, "KeyError": KeyError
}

def _safe_import(name, globals=None, locals=None, fromlist=(), level=0):
    base_pkg = name.split(".")[0]
    if base_pkg not in ALLOWED_MODULES:
        raise ImportError(f"ممنوع أمنياً: استيراد مكتبة '{name}' غير مصرح به في البيئة السحابية.")
    return __import__(name, globals, locals, fromlist, level)

SAFE_BUILTINS["__import__"] = _safe_import

def verify_python_ast(code_str: str):
    if len(code_str) > 6000:
        return False, "حجم الكود يتجاوز الحد الأقصى المسموح به (6000 حرف)."
    if re.search(r"\bwhile\s+True\b|\bwhile\s+1\b", code_str):
        return False, "تم حظر الحلقة اللانهائية (while True) لحماية استقرار الخادم."
    try:
        tree = ast.parse(code_str)
    except SyntaxError as e:
        return False, f"خطأ في صياغة الكود (SyntaxError) في السطر {e.lineno}: {e.msg}"

    for node in ast.walk(tree):
        if isinstance(node, ast.Attribute):
            if node.attr.startswith("__") and node.attr.endswith("__"):
                return False, f"تم حظر الوصول للسمة الداخلية '{node.attr}' لأسباب أمنية."
        if isinstance(node, ast.Name):
            if node.id.startswith("__") or node.id in {"eval", "exec", "compile", "open", "input", "globals", "locals", "vars", "dir", "getattr", "setattr", "delattr"}:
                return False, f"تم حظر استخدام الدالة أو المتغير المقيد '{node.id}'."
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] not in ALLOWED_MODULES:
                    return False, f"مكتبة '{alias.name}' غير مسموح باستيرادها."
        if isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] not in ALLOWED_MODULES:
                return False, f"مكتبة '{node.module}' غير مسموح باستيرادها."
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.Constant) and isinstance(node.right.value, (int, float)):
                if abs(node.right.value) > 10000:
                    return False, "الأس الرياضي كبير جداً وقد يسبب استهلاكاً مفرطاً للمعالج."
    return True, "آمن"

def execute_sandboxed(code_str: str):
    safe, msg = verify_python_ast(code_str)
    if not safe:
        raise PermissionError(msg)
    restricted_globals = {"__builtins__": SAFE_BUILTINS}
    exec(code_str, restricted_globals, {})

def sanitize_html(text: str) -> str:
    return html.escape(str(text))

def sanitize_color(color_str: str) -> str:
    c = str(color_str).strip()
    if re.match(r"^#[0-9a-fA-F]{3,8}$", c) or re.match(r"^[a-zA-Z]{3,20}$", c):
        return c
    return "#00f2fe"

def check_rate_limit(action_key: str, cooldown: int = 12, max_per_session: int = 30):
    now = time.time()
    count = st.session_state.get(f"count_{action_key}", 0)
    if count >= max_per_session:
        return False, "لقد وصلت إلى الحد الأقصى للطلبات المسموحة في هذه الجلسة."
    last_time = st.session_state.get(f"last_{action_key}", 0)
    if now - last_time < cooldown:
        rem = int(cooldown - (now - last_time))
        return False, f"يرجى الانتظار {rem} ثانية قبل إرسال الطلب التالي."
    st.session_state[f"last_{action_key}"] = now
    st.session_state[f"count_{action_key}"] = count + 1
    return True, "مسموح"
