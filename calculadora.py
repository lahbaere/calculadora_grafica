import ast
import math
import operator
import re
import tkinter as tk
from tkinter import messagebox


# CORES
FUNDO = "#202124"
VISOR = "#303134"
NUMEROS = "#3c4043"
OPERACOES = "#f29900"
ESPECIAIS = "#5f6368"
BRANCO = "#ffffff"

# Operações permitidas
OPERACOES_MATEMATICAS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv
}


# CÁLCULOS

class Percentual:
    def __init__(self, valor):
        self.valor = valor


def avaliar(no):
    if isinstance(no, ast.Constant):
        if type(no.value) in (int, float):
            return no.value
        raise ValueError

    if isinstance(no, ast.UnaryOp):
        valor = avaliar(no.operand)

        if isinstance(no.op, ast.UAdd):
            return valor
        if isinstance(no.op, ast.USub):
            return Percentual(-valor.valor) if isinstance(valor, Percentual) else -valor

        raise ValueError

    if isinstance(no, ast.Call):
        if (isinstance(no.func, ast.Name) and no.func.id == "P"
                and len(no.args) == 1 and not no.keywords):
            return Percentual(avaliar(no.args[0]))
        raise ValueError

    if isinstance(no, ast.BinOp):
        esquerda = avaliar(no.left)
        direita = avaliar(no.right)

        if isinstance(direita, Percentual):
            p = direita.valor / 100

            if isinstance(no.op, ast.Add):
                return esquerda + esquerda * p
            if isinstance(no.op, ast.Sub):
                return esquerda - esquerda * p
            if isinstance(no.op, ast.Mult):
                return esquerda * p
            if isinstance(no.op, ast.Div):
                return esquerda / p

        if isinstance(esquerda, Percentual):
            esquerda = esquerda.valor / 100

        tipo = type(no.op)

        if tipo not in OPERACOES_MATEMATICAS:
            raise ValueError

        return OPERACOES_MATEMATICAS[tipo](esquerda, direita)

    raise ValueError


def calcular_expressao(expressao):
    if len(expressao) > 100:
        raise ValueError

    expressao = re.sub(
        r"(\d+(?:[.,]\d+)?)%",
        r"P(\1)",
        expressao
    )

    expressao = expressao.replace(",", ".")
    expressao = expressao.replace("×", "*").replace("÷", "/")

    arvore = ast.parse(expressao, mode="eval")
    resultado = avaliar(arvore.body)

    if isinstance(resultado, Percentual):
        resultado = resultado.valor / 100

    if type(resultado) not in (int, float) or not math.isfinite(resultado):
        raise ValueError

    return resultado


def formatar_resultado(valor):
    if isinstance(valor, float):
        if valor.is_integer():
            return str(int(valor))
        return f"{valor:.12f}".rstrip("0").rstrip(".").replace(".", ",")

    return str(valor)


# INTERAÇÃO COM O VISOR

def adicionar(valor):
    global resultado_exibido

    atual = visor_texto.get()

    if resultado_exibido:
        if valor not in "+-×÷":
            atual = ""
        resultado_exibido = False

    if len(atual) < 100:
        visor_texto.set(atual + valor)


def limpar():
    global resultado_exibido
    visor_texto.set("")
    resultado_exibido = False


def apagar():
    global resultado_exibido
    visor_texto.set(visor_texto.get()[:-1])
    resultado_exibido = False


def decimal():
    global resultado_exibido

    expressao = visor_texto.get()

    if resultado_exibido:
        expressao = ""
        resultado_exibido = False

    numero = re.split(r"[+\-×÷]", expressao)[-1]

    if "," not in numero and "." not in numero:
        visor_texto.set(expressao + ("0," if not numero else ","))


def percentual():
    expressao = visor_texto.get()

    if expressao and re.search(r"\d$", expressao) and len(expressao) < 100:
        visor_texto.set(expressao + "%")


def trocar_sinal():
    global resultado_exibido

    expressao = visor_texto.get()

    if resultado_exibido:
        expressao = ""
        resultado_exibido = False

    numero = re.search(r"\d+(?:[.,]\d*)?$", expressao)

    if not numero:
        return

    inicio = numero.start()
    antes = expressao[:inicio]

    if antes.endswith("-") and (
        len(antes) == 1 or antes[-2] in "+-×÷"
    ):
        expressao = antes[:-1] + expressao[inicio:]
    else:
        expressao = antes + "-" + expressao[inicio:]

    visor_texto.set(expressao)


def calcular():
    global resultado_exibido

    expressao = visor_texto.get()

    if not expressao:
        return

    try:
        resultado = calcular_expressao(expressao)
        visor_texto.set(formatar_resultado(resultado))
        resultado_exibido = True

    except ZeroDivisionError:
        messagebox.showerror("Erro", "Não é possível dividir por zero.")

    except (ValueError, SyntaxError, TypeError, OverflowError):
        messagebox.showerror("Erro", "Digite uma expressão matemática válida.")


# JANELA

janela = tk.Tk()
janela.title("Calculadora Gráfica")
janela.geometry("350x500")
janela.resizable(False, False)
janela.configure(bg=FUNDO)

visor_texto = tk.StringVar()
resultado_exibido = False

visor = tk.Entry(
    janela,
    textvariable=visor_texto,
    font=("Arial", 24),
    bg=VISOR,
    fg=BRANCO,
    justify="right",
    state="readonly",
    readonlybackground=VISOR,
    borderwidth=0
)
visor.grid(row=0, column=0, columnspan=4, padx=10, pady=20,
           ipady=20, sticky="nsew")


# BOTÕES

botoes = [
    ("C", limpar, ESPECIAIS),
    ("⌫", apagar, ESPECIAIS),
    ("%", percentual, ESPECIAIS),
    ("÷", lambda: adicionar("÷"), OPERACOES),

    ("7", lambda: adicionar("7"), NUMEROS),
    ("8", lambda: adicionar("8"), NUMEROS),
    ("9", lambda: adicionar("9"), NUMEROS),
    ("×", lambda: adicionar("×"), OPERACOES),

    ("4", lambda: adicionar("4"), NUMEROS),
    ("5", lambda: adicionar("5"), NUMEROS),
    ("6", lambda: adicionar("6"), NUMEROS),
    ("-", lambda: adicionar("-"), OPERACOES),

    ("1", lambda: adicionar("1"), NUMEROS),
    ("2", lambda: adicionar("2"), NUMEROS),
    ("3", lambda: adicionar("3"), NUMEROS),
    ("+", lambda: adicionar("+"), OPERACOES),

    ("+/-", trocar_sinal, ESPECIAIS),
    ("0", lambda: adicionar("0"), NUMEROS),
    (",", decimal, NUMEROS),
    ("=", calcular, OPERACOES)
]

for i, (texto, funcao, cor) in enumerate(botoes):
    tk.Button(
        janela,
        text=texto,
        command=funcao,
        font=("Arial", 16, "bold"),
        bg=cor,
        fg=BRANCO,
        activebackground=cor,
        activeforeground=BRANCO,
        borderwidth=0,
        cursor="hand2"
    ).grid(
        row=i // 4 + 1,
        column=i % 4,
        padx=4,
        pady=4,
        sticky="nsew",
        ipadx=5,
        ipady=12
    )


for coluna in range(4):
    janela.columnconfigure(coluna, weight=1)

for linha in range(1, 6):
    janela.rowconfigure(linha, weight=1)


janela.mainloop()
