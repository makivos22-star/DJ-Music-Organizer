from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def replace_once(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"Expected exactly one match in {path}, found {count}")
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


app = ROOT / "app.py"
replace_once(
    app,
    'APP_VERSION = "0.2.0"',
    'APP_VERSION = "0.2.1"',
)
replace_once(
    app,
    '''        ttk.Label(wrap,text="BEATDANCE STUDIO",style="Title.TLabel").pack(anchor="w")
        ttk.Label(wrap,text="Transforme qualquer música em um videoclipe vertical com personagens que dançam no ritmo.",style="Sub.TLabel").pack(anchor="w",pady=(2,18))
''',
    '''        style.configure("Accent.TButton",background="#6B36D8",foreground="white",font=("Segoe UI",12,"bold"),padding=(14,14))
        header=ttk.Frame(wrap); header.pack(fill="x",pady=(0,8))
        heading=ttk.Frame(header); heading.pack(side="left",fill="x",expand=True)
        ttk.Label(heading,text="BEATDANCE STUDIO",style="Title.TLabel").pack(anchor="w")
        ttk.Label(heading,text="Transforme sua música em um videoclipe vertical.",style="Sub.TLabel").pack(anchor="w",pady=(2,0))
        self.go=ttk.Button(header,text="CONVERTER PARA VÍDEO  •  1:10",style="Accent.TButton",command=self._start)
        self.go.pack(side="right",padx=(12,0),ipadx=8,ipady=7)
        ttk.Label(wrap,text="Escolha a música, selecione os personagens e defina onde salvar. Depois clique em CONVERTER PARA VÍDEO.",style="Sub.TLabel").pack(anchor="w",pady=(0,12))
''',
)
replace_once(
    app,
    '''        self.go=ttk.Button(bottom,text="GERAR MEU VÍDEO",style="Accent.TButton",command=self._start); self.go.pack(anchor="e",pady=(10,0))
''',
    '''        # O botão principal fica no cabeçalho para permanecer visível em telas menores.
''',
)

installer = ROOT / "installer.iss"
replace_once(installer, '#define MyAppVersion "0.2.0"', '#define MyAppVersion "0.2.1"')
print("Interface atualizada: botão de conversão visível no cabeçalho; versão 0.2.1.")
