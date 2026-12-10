"""Tkinter desktop application."""
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import sympy as sp
import numpy as np
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
from config import APP_NAME, DATA_DIR, HISTORY_FILE, SETTINGS_FILE, DEFAULT_SETTINGS
from core.engine import CalculationEngine
from history.history_manager import HistoryManager
from algebra.equations import Algebra
from algebra.calculus import derivative, integrate, limit, taylor
from complex_numbers import complex_operations as co
from matrix import matrix_operations as mo
from statistics_module import statistical_operations as st
from number_system import conversions as ns
from graphing.plotter import Plotter
from utils.helpers import parse_number_list, parse_matrix
from interface.themes import palette

class CalculatorApp:
    SECTIONS = ["Basic", "Scientific", "Algebra", "Complex", "Matrix", "Statistics",
                "Number Systems", "Graphing", "History", "Settings"]
    def __init__(self, root):
        self.root = root
        self.settings = self._load_settings()
        self.engine = CalculationEngine(self.settings["angle_mode"], self.settings["precision"])
        self.history = HistoryManager(HISTORY_FILE)
        self.memory = 0
        self.current_section = "Basic"
        self.colors = palette(self.settings["theme"])
        self.root.title(APP_NAME); self.root.geometry("1180x760"); self.root.minsize(920,620)
        self._style(); self._build_shell(); self.show_section("Basic")
        self.root.bind("<Return>", lambda e: self.calculate())
        self.root.bind("<KP_Enter>", lambda e: self.calculate())
        self.root.bind("<Escape>", lambda e: self.clear())
        self.root.bind("<Control-c>", lambda e: self.copy_result())
        self.root.bind("<BackSpace>", lambda e: self.backspace())
        self.root.bind("<Key>", self._keyboard_insert)

    def _load_settings(self):
        import json
        DATA_DIR.mkdir(exist_ok=True)
        try: return {**DEFAULT_SETTINGS, **json.loads(SETTINGS_FILE.read_text(encoding="utf-8"))}
        except (OSError, ValueError): return dict(DEFAULT_SETTINGS)
    def _save_settings(self):
        import json
        SETTINGS_FILE.write_text(json.dumps(self.settings, indent=2), encoding="utf-8")
    def _style(self):
        c=self.colors; self.root.configure(bg=c["bg"])
        style=ttk.Style()
        try: style.theme_use("clam")
        except tk.TclError: pass
        style.configure("TCombobox", fieldbackground=c["entry"], background=c["button"], foreground=c["text"])
    def _build_shell(self):
        c=self.colors
        self.shell=tk.Frame(self.root,bg=c["bg"]); self.shell.pack(fill="both",expand=True)
        self.sidebar=tk.Frame(self.shell,bg=c["panel"],width=205); self.sidebar.pack(side="left",fill="y"); self.sidebar.pack_propagate(False)
        tk.Label(self.sidebar,text="SCIENTIFIC\nCALCULATOR",bg=c["panel"],fg=c["text"],font=("Segoe UI",16,"bold"),justify="left").pack(anchor="w",padx=20,pady=(24,20))
        for section in self.SECTIONS:
            tk.Button(self.sidebar,text=section,anchor="w",relief="flat",bd=0,bg=c["panel"],fg=c["muted"],
                      activebackground=c["button_hover"],activeforeground=c["text"],font=("Segoe UI",10),
                      padx=20,pady=11,command=lambda s=section:self.show_section(s)).pack(fill="x")
        tk.Label(self.sidebar,text="DEVELOPED BY\nInam Ur Rehman",bg=c["panel"],fg=c["muted"],font=("Segoe UI",9),justify="left").pack(side="bottom",anchor="w",padx=20,pady=20)
        self.main=tk.Frame(self.shell,bg=c["bg"]); self.main.pack(side="left",fill="both",expand=True,padx=24,pady=22)
    def _clear_main(self):
        for child in self.main.winfo_children(): child.destroy()
    def _header(self,title,subtitle=""):
        c=self.colors
        tk.Label(self.main,text=title,bg=c["bg"],fg=c["text"],font=("Segoe UI",23,"bold")).pack(anchor="w")
        if subtitle: tk.Label(self.main,text=subtitle,bg=c["bg"],fg=c["muted"],font=("Segoe UI",10)).pack(anchor="w",pady=(3,18))
    def _entry(self,parent=None,default="",width=50):
        c=self.colors
        e=tk.Entry(parent or self.main,bg=c["entry"],fg=c["text"],insertbackground=c["text"],relief="flat",
                   font=("Consolas",14),width=width,highlightthickness=1,highlightbackground=c["border"])
        e.insert(0,default); e.pack(fill="x",ipady=12,pady=7); return e
    def _button(self,parent,text,command,accent=False):
        c=self.colors
        b=tk.Button(parent,text=text,command=command,bg=c["accent"] if accent else c["button"],fg="#FFFFFF" if accent else c["text"],
                    activebackground=c["button_hover"],activeforeground=c["text"],relief="flat",bd=0,
                    font=("Segoe UI",10,"bold"),padx=12,pady=10,cursor="hand2")
        return b
    def _result(self,text, parent=None):
        c=self.colors
        if not hasattr(self,"result_label") or not self.result_label.winfo_exists():
            self.result_label=tk.Label(parent or self.main,text="",bg=c["panel"],fg=c["success"],font=("Consolas",17,"bold"),anchor="w",padx=15,pady=16)
            self.result_label.pack(fill="x",pady=12)
        self.result_label.config(text=str(text))
    def show_section(self,section):
        self.current_section=section; self._clear_main()
        getattr(self,"show_"+section.lower().replace(" ","_"))()
    def show_basic(self):
        self._header("Basic Calculator","Fast, safe arithmetic with keyboard support")
        c=self.colors
        self.expression=self._entry(default="")
        self.expression.bind("<Return>",lambda e:self.calculate())
        self.result_label=tk.Label(self.main,text="Ready",bg=c["panel"],fg=c["success"],font=("Consolas",19,"bold"),anchor="e",padx=18,pady=18); self.result_label.pack(fill="x",pady=10)
        keys=[["MC","MR","M+","M-","⌫"],["(",")","%","÷","×"],["7","8","9","-","√"],["4","5","6","+","x²"],["1","2","3","^","1/x"],["0",".","π","e","="],["sin(","cos(","tan(","log(","ln("],["asin(","acos(","atan(","sqrt(","factorial("]]
        for row in keys:
            frame=tk.Frame(self.main,bg=c["bg"]); frame.pack(fill="x",pady=3)
            for key in row:
                command=(lambda k=key:self.key_action(k))
                self._button(frame,key,command,accent=key=="=").pack(side="left",fill="x",expand=True,padx=3)
        bottom=tk.Frame(self.main,bg=c["bg"]); bottom.pack(fill="x",pady=7)
        self._button(bottom,"Clear",self.clear).pack(side="left",padx=3)
        self._button(bottom,"Copy result",self.copy_result).pack(side="left",padx=3)
        self._button(bottom,"DEG / RAD",self.toggle_angle).pack(side="left",padx=3)
        self._button(bottom,"Use Ans",lambda:self._insert("Ans")).pack(side="left",padx=3)
        self._button(bottom,"Calculate",self.calculate,True).pack(side="right",padx=3)
    def _insert(self,text):
        if hasattr(self,"expression") and self.expression.winfo_exists():
            self.expression.insert(tk.INSERT,text); self.expression.focus_set()
    def key_action(self,key):
        actions={"=":self.calculate,"MC":lambda:self.engine.memory_clear(),"MR":lambda:self._insert(str(self.engine.memory_recall())),
                 "M+":lambda:self.engine.memory_add(self.engine.ans),"M-":lambda:self.engine.memory_subtract(self.engine.ans),
                 "⌫":self.backspace,"÷":lambda:self._insert("/"),"×":lambda:self._insert("*"),
                 "%":lambda:self._insert("/100"),"√":lambda:self._insert("sqrt("),
                 "x²":lambda:self._insert("**2"),"1/x":lambda:self._insert("1/")}
        actions.get(key,lambda:self._insert(key))()
    def calculate(self):
        try:
            expr=self.expression.get().replace("π","pi").replace("×","*").replace("÷","/")
            result=self.engine.calculate(expr); formatted=self.engine.format_result(result)
            self.result_label.config(text=formatted,fg=self.colors["success"])
            self.history.add(expr,formatted)
        except Exception as exc:
            self.result_label.config(text=f"Error: {exc}",fg=self.colors["error"])
    def clear(self):
        if hasattr(self,"expression") and self.expression.winfo_exists(): self.expression.delete(0,tk.END)
        if hasattr(self,"result_label") and self.result_label.winfo_exists(): self.result_label.config(text="Ready",fg=self.colors["success"])
    def backspace(self):
        if hasattr(self,"expression") and self.expression.winfo_exists():
            pos=self.expression.index(tk.INSERT)
            if pos: self.expression.delete(pos-1,pos)
    def copy_result(self):
        if hasattr(self,"result_label") and self.result_label.winfo_exists():
            value=self.result_label.cget("text")
            if value and not value.startswith("Error"):
                self.root.clipboard_clear(); self.root.clipboard_append(value)
    def toggle_angle(self):
        self.settings["angle_mode"]="RAD" if self.settings["angle_mode"]=="DEG" else "DEG"
        self.engine.angle_mode=self.settings["angle_mode"]; self._save_settings()
        messagebox.showinfo("Angle mode",f"Angle mode: {self.settings['angle_mode']}")
    def _keyboard_insert(self,event):
        if event.char and event.char in "0123456789.+-*/%^()":
            if hasattr(self,"expression") and self.expression.winfo_exists() and self.root.focus_get() != self.expression:
                self._insert(event.char)
    def _tool_page(self,title,description,fields,action):
        self._header(title,description); entries={}
        for label,default in fields:
            tk.Label(self.main,text=label,bg=self.colors["bg"],fg=self.colors["muted"],font=("Segoe UI",10,"bold")).pack(anchor="w",pady=(8,0))
            entries[label]=self._entry(default=default)
        out=tk.Label(self.main,text="Result will appear here",bg=self.colors["panel"],fg=self.colors["success"],font=("Consolas",14),anchor="w",justify="left",wraplength=850,padx=14,pady=16)
        out.pack(fill="x",pady=16)
        def run():
            try: out.config(text=str(action({k:e.get() for k,e in entries.items()})),fg=self.colors["success"])
            except Exception as exc: out.config(text=f"Error: {exc}",fg=self.colors["error"])
        self._button(self.main,"Run calculation",run,True).pack(anchor="e")
    def show_scientific(self):
        self._tool_page("Scientific Functions","Use standard function names and radians/degrees mode.",
            [("Expression","sin(30) + log(100) + ln(e)")],lambda d:self.engine.format_result(self.engine.calculate(d["Expression"].replace("π","pi"))))
    def show_algebra(self):
        def act(d):
            a=Algebra(); op=d["Operation"].lower(); expr=d["Expression"]
            if op=="simplify": return a.simplify(expr)
            if op=="factor": return a.factor(expr)
            if op=="expand": return a.expand(expr)
            if op=="solve": return a.solve(expr,d["Variable"])
            if op=="differentiate": return derivative(expr,d["Variable"],int(d["Order"]))
            if op=="integrate": return integrate(expr,d["Variable"])
            if op=="limit": return limit(expr,d["Variable"],sp.sympify(d["Point"]))
            if op=="taylor": return taylor(expr,d["Variable"],sp.sympify(d["Point"]),int(d["Order"]))
            raise ValueError("Unknown operation.")
        self._tool_page("Algebra & Calculus","Symbolic operations powered by SymPy.",
            [("Operation","solve"),("Expression","x**2 - 5*x + 6"),("Variable","x"),("Order","1"),("Point","0")],act)
    def show_complex(self):
        def act(d):
            a=complex(d["First"]); b=complex(d["Second"]); op=d["Operation"].lower()
            funcs={"add":lambda:co.add(a,b),"subtract":lambda:co.subtract(a,b),"multiply":lambda:co.multiply(a,b),
                   "divide":lambda:co.divide(a,b),"modulus":lambda:co.modulus(a),"conjugate":lambda:co.conjugate(a),
                   "polar":lambda:co.polar(a),"square roots":lambda:co.square_roots(a)}
            return funcs[op]()
        self._tool_page("Complex Numbers","Enter values such as 2+3j.",
            [("Operation","add"),("First","2+3j"),("Second","1-4j")],act)
    def show_matrix(self):
        def act(d):
            a=parse_matrix(d["Matrix A"]); b=parse_matrix(d["Matrix B"]); op=d["Operation"].lower()
            funcs={"add":lambda:mo.add(a,b),"subtract":lambda:mo.subtract(a,b),"multiply":lambda:mo.multiply(a,b),
                   "transpose":lambda:mo.transpose(a),"determinant":lambda:mo.determinant(a),"inverse":lambda:mo.inverse(a),
                   "rank":lambda:mo.rank(a),"eigen":lambda:mo.eigen(a),"power":lambda:mo.power(a,int(d["Power"]))}
            return funcs[op]()
        self._tool_page("Matrix Operations","Rows use commas; separate rows with semicolons. Example: 1,2;3,4",
            [("Operation","determinant"),("Matrix A","1,2;3,4"),("Matrix B","1,0;0,1"),("Power","2")],act)
    def show_statistics(self):
        def act(d):
            v=parse_number_list(d["Data"]); op=d["Operation"].lower()
            funcs={"mean":st.mean,"median":st.median,"mode":st.mode,"range":st.data_range,
                   "variance":st.variance,"population variance":lambda x:st.variance(x,False),
                   "standard deviation":st.standard_deviation,"quartiles":st.quartiles}
            if op=="combination": return st.combination(int(d["n"]),int(d["r"]))
            if op=="permutation": return st.permutation(int(d["n"]),int(d["r"]))
            return funcs[op](v)
        self._tool_page("Statistics & Probability","Enter comma-separated numeric observations.",
            [("Operation","mean"),("Data","2,4,4,4,5,5,7,9"),("n","5"),("r","2")],act)
    def show_number_systems(self):
        def act(d):
            op=d["Operation"].lower()
            if op=="convert": return ns.convert(d["Value"],int(d["Source base"]),int(d["Target base"]))
            return ns.binary_arithmetic(d["Value"],d["Second value"],d["Operation"])
        self._tool_page("Number Systems","Convert bases 2–36 or perform binary arithmetic.",
            [("Operation","convert"),("Value","101101"),("Source base","2"),("Target base","16"),("Second value","11")],act)
    def show_graphing(self):
        self._header("Graphing","Plot one or more expressions in x. Matplotlib toolbar supports zoom and pan.")
        self.graph_expr=self._entry(default="sin(x), x**2/10")
        row=tk.Frame(self.main,bg=self.colors["bg"]); row.pack(fill="x",pady=5)
        self.xmin=self._entry(row,"-10",8); self.xmax=self._entry(row,"10",8)
        self.graph_area=tk.Frame(self.main,bg=self.colors["bg"]); self.graph_area.pack(fill="both",expand=True)
        self._button(self.main,"Plot functions",self.draw_graph,True).pack(anchor="e",pady=8)
    def draw_graph(self):
        try:
            expressions=[x.strip() for x in self.graph_expr.get().split(",") if x.strip()]
            fig=Plotter(self.settings["angle_mode"]).plot(expressions,self.xmin.get(),self.xmax.get(),self.settings["graph_points"])
            for w in self.graph_area.winfo_children(): w.destroy()
            canvas=FigureCanvasTkAgg(fig,master=self.graph_area); canvas.draw()
            canvas.get_tk_widget().pack(fill="both",expand=True)
            NavigationToolbar2Tk(canvas,self.graph_area).update()
        except Exception as exc: messagebox.showerror("Graph error",str(exc))
    def show_history(self):
        self._header("Calculation History","Persistent local history; search, remove, clear or export.")
        search=self._entry(default="",width=40)
        area=tk.Frame(self.main,bg=self.colors["panel"]); area.pack(fill="both",expand=True,pady=10)
        def refresh(*_):
            for w in area.winfo_children(): w.destroy()
            entries=self.history.search(search.get()) if search.get() else self.history.all()
            for item in entries:
                line=tk.Frame(area,bg=self.colors["panel"]); line.pack(fill="x",padx=10,pady=5)
                tk.Label(line,text=f"{item['expression']}  =  {item['result']}",bg=self.colors["panel"],fg=self.colors["text"],anchor="w").pack(side="left",fill="x",expand=True)
                self._button(line,"Delete",lambda i=item["id"]:(self.history.delete(i),refresh())).pack(side="right")
        search.bind("<KeyRelease>",refresh); refresh()
        buttons=tk.Frame(self.main,bg=self.colors["bg"]); buttons.pack(fill="x")
        self._button(buttons,"Clear history",lambda:(self.history.clear(),refresh())).pack(side="left",padx=4)
        self._button(buttons,"Export JSON",self.export_history).pack(side="left",padx=4)
    def export_history(self):
        path=filedialog.asksaveasfilename(defaultextension=".json",filetypes=[("JSON","*.json")])
        if path: self.history.export(path)
    def show_settings(self):
        self._header("Settings","Preferences are saved locally.")
        theme=tk.StringVar(value=self.settings["theme"]); angle=tk.StringVar(value=self.settings["angle_mode"])
        precision=tk.IntVar(value=self.settings["precision"])
        for label,var,values in [("Theme",theme,["dark","light"]),("Angle mode",angle,["DEG","RAD"])]:
            tk.Label(self.main,text=label,bg=self.colors["bg"],fg=self.colors["text"]).pack(anchor="w",pady=(15,4))
            ttk.Combobox(self.main,textvariable=var,values=values,state="readonly").pack(anchor="w")
        tk.Label(self.main,text="Display precision",bg=self.colors["bg"],fg=self.colors["text"]).pack(anchor="w",pady=(15,4))
        tk.Spinbox(self.main,from_=4,to=16,textvariable=precision,width=8).pack(anchor="w")
        def save():
            self.settings.update(theme=theme.get(),angle_mode=angle.get(),precision=precision.get())
            self.engine.angle_mode=angle.get(); self.engine.precision=precision.get(); self._save_settings()
            self.colors=palette(theme.get()); self._style()
            self.shell.destroy(); self._build_shell(); self.show_section("Settings")
        self._button(self.main,"Save settings & apply theme",save,True).pack(anchor="w",pady=22)
