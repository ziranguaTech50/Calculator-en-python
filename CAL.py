import tkinter as tk
from tkinter import font, messagebox
import math

class CalculadoraLlamativa:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculadora Llamativa")
        self.root.geometry("400x600")
        self.root.resizable(False, False)
        self.root.configure(bg="#1a1a2e")
        
        # Configurar fuente personalizada
        self.fuente_principal = font.Font(family="Helvetica", size=18, weight="bold")
        self.fuente_botones = font.Font(family="Arial", size=14, weight="bold")
        
        # Variables
        self.expresion = ""
        self.memoria = 0
        self.historial = []
        
        # Configurar colores
        self.colores = {
            "fondo": "#1a1a2e",
            "display": "#16213e",
            "display_texto": "#0fce7c",
            "boton_num": "#0f3460",
            "boton_num_texto": "#ffffff",
            "boton_op": "#e94560",
            "boton_op_texto": "#ffffff",
            "boton_especial": "#533483",
            "boton_especial_texto": "#ffffff"
        }
        
        self.crear_interfaz()
        self.configurar_bindings()
    
    def crear_interfaz(self):
        # Frame principal
        self.main_frame = tk.Frame(self.root, bg=self.colores["fondo"])
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Título
        titulo = tk.Label(
            self.main_frame,
            text="⚡ CALCULADORA LLAMATIVA ⚡",
            font=("Arial", 16, "bold"),
            bg=self.colores["fondo"],
            fg="#e94560",
            pady=10
        )
        titulo.pack(fill=tk.X)
        
        # Display para la expresión
        self.display = tk.Entry(
            self.main_frame,
            font=self.fuente_principal,
            bg=self.colores["display"],
            fg=self.colores["display_texto"],
            borderwidth=0,
            justify=tk.RIGHT,
            insertbackground=self.colores["display_texto"]
        )
        self.display.pack(fill=tk.X, pady=(0, 10), ipady=15)
        self.display.insert(0, "0")
        
        # Frame para los botones
        self.botones_frame = tk.Frame(self.main_frame, bg=self.colores["fondo"])
        self.botones_frame.pack(fill=tk.BOTH, expand=True)
        
        # Definir botones
        botones = [
            # Fila 1
            ["MC", "MR", "M+", "M-", "C"],
            # Fila 2
            ["√", "x²", "1/x", "±", "⌫"],
            # Fila 3
            ["(", ")", "x^y", "/", "%"],
            # Fila 4
            ["7", "8", "9", "*", "sin"],
            # Fila 5
            ["4", "5", "6", "-", "cos"],
            # Fila 6
            ["1", "2", "3", "+", "tan"],
            # Fila 7
            ["0", ".", "π", "=", "log"]
        ]
        
        # Crear botones
        for i, fila in enumerate(botones):
            self.botones_frame.rowconfigure(i, weight=1)
            for j, texto in enumerate(fila):
                self.botones_frame.columnconfigure(j, weight=1)
                
                # Determinar tipo de botón para el color
                if texto in ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "."]:
                    bg_color = self.colores["boton_num"]
                    fg_color = self.colores["boton_num_texto"]
                elif texto in ["+", "-", "*", "/", "=", "x^y", "%"]:
                    bg_color = self.colores["boton_op"]
                    fg_color = self.colores["boton_op_texto"]
                else:
                    bg_color = self.colores["boton_especial"]
                    fg_color = self.colores["boton_especial_texto"]
                
                # Crear botón con efectos visuales
                btn = tk.Button(
                    self.botones_frame,
                    text=texto,
                    font=self.fuente_botones,
                    bg=bg_color,
                    fg=fg_color,
                    activebackground=self.aclarar_color(bg_color, 30),
                    activeforeground=fg_color,
                    borderwidth=0,
                    relief=tk.FLAT,
                    cursor="hand2",
                    padx=5,
                    pady=5
                )
                
                # Agregar efecto hover
                btn.bind("<Enter>", lambda e, b=btn: self.on_enter(e, b))
                btn.bind("<Leave>", lambda e, b=btn: self.on_leave(e, b))
                
                # Asignar comando
                if texto == "=":
                    btn.config(command=self.calcular)
                elif texto == "C":
                    btn.config(command=self.limpiar)
                elif texto == "⌫":
                    btn.config(command=self.borrar_ultimo)
                elif texto == "±":
                    btn.config(command=self.cambiar_signo)
                else:
                    btn.config(command=lambda t=texto: self.agregar_a_expresion(t))
                
                btn.grid(row=i, column=j, sticky="nsew", padx=2, pady=2)
    
    def aclarar_color(self, color, porcentaje):
        """Aclara un color hexadecimal"""
        color = color.lstrip('#')
        r, g, b = tuple(int(color[i:i+2], 16) for i in (0, 2, 4))
        
        r = min(255, r + porcentaje)
        g = min(255, g + porcentaje)
        b = min(255, b + porcentaje)
        
        return f'#{r:02x}{g:02x}{b:02x}'
    
    def on_enter(self, event, boton):
        """Efecto hover al entrar al botón"""
        boton.config(relief=tk.RAISED, bd=2)
    
    def on_leave(self, event, boton):
        """Efecto hover al salir del botón"""
        boton.config(relief=tk.FLAT, bd=0)
    
    def configurar_bindings(self):
        """Configurar eventos de teclado"""
        self.root.bind("<Return>", lambda e: self.calcular())
        self.root.bind("<Escape>", lambda e: self.limpiar())
        self.root.bind("<BackSpace>", lambda e: self.borrar_ultimo())
        
        # Números
        for i in range(10):
            self.root.bind(str(i), lambda e, num=i: self.agregar_a_expresion(str(num)))
        
        # Operadores
        self.root.bind("+", lambda e: self.agregar_a_expresion("+"))
        self.root.bind("-", lambda e: self.agregar_a_expresion("-"))
        self.root.bind("*", lambda e: self.agregar_a_expresion("*"))
        self.root.bind("/", lambda e: self.agregar_a_expresion("/"))
        self.root.bind(".", lambda e: self.agregar_a_expresion("."))
    
    def agregar_a_expresion(self, valor):
        """Agrega un valor a la expresión actual"""
        if self.expresion == "0" and valor.isdigit():
            self.expresion = valor
        else:
            # Reemplazar operadores especiales
            if valor == "x^y":
                valor = "**"
            elif valor == "x²":
                self.expresion += "**2"
                self.actualizar_display()
                return
            elif valor == "√":
                self.expresion = f"math.sqrt({self.expresion})"
                self.calcular()
                return
            elif valor == "1/x":
                self.expresion = f"1/({self.expresion})"
                self.calcular()
                return
            elif valor == "sin":
                self.expresion = f"math.sin(math.radians({self.expresion}))"
                self.calcular()
                return
            elif valor == "cos":
                self.expresion = f"math.cos(math.radians({self.expresion}))"
                self.calcular()
                return
            elif valor == "tan":
                self.expresion = f"math.tan(math.radians({self.expresion}))"
                self.calcular()
                return
            elif valor == "log":
                self.expresion = f"math.log10({self.expresion})"
                self.calcular()
                return
            elif valor == "π":
                valor = str(math.pi)
            
            self.expresion += valor
        
        self.actualizar_display()
    
    def actualizar_display(self):
        """Actualiza el display con la expresión actual"""
        self.display.delete(0, tk.END)
        # Mostrar expresión formateada (reemplazar ** por ^ para mejor visualización)
        expresion_formateada = self.expresion.replace("**", "^")
        self.display.insert(0, expresion_formateada if expresion_formateada else "0")
    
    def calcular(self):
        """Evalúa la expresión matemática"""
        try:
            if not self.expresion:
                return
            
            # Reemplazar símbolos para evaluación
            expresion_eval = self.expresion.replace("^", "**")
            
            # Evaluar expresión
            resultado = eval(expresion_eval, {"__builtins__": None}, {"math": math})
            
            # Redondear si es necesario
            if isinstance(resultado, float):
                if resultado.is_integer():
                    resultado = int(resultado)
                else:
                    resultado = round(resultado, 10)
            
            # Guardar en historial
            self.historial.append(f"{self.expresion} = {resultado}")
            if len(self.historial) > 10:
                self.historial.pop(0)
            
            # Actualizar expresión y display
            self.expresion = str(resultado)
            self.actualizar_display()
            
            # Efecto visual de cálculo exitoso
            self.display.config(fg="#0fce7c")
            self.root.after(200, lambda: self.display.config(fg=self.colores["display_texto"]))
            
        except ZeroDivisionError:
            messagebox.showerror("Error", "¡No se puede dividir por cero!")
            self.limpiar()
        except Exception as e:
            messagebox.showerror("Error", f"Expresión inválida: {e}")
            self.limpiar()
    
    def limpiar(self):
        """Limpia la expresión actual"""
        self.expresion = ""
        self.actualizar_display()
        
        # Efecto visual
        self.display.config(bg="#e94560")
        self.root.after(100, lambda: self.display.config(bg=self.colores["display"]))
    
    def borrar_ultimo(self):
        """Borra el último carácter de la expresión"""
        self.expresion = self.expresion[:-1]
        if not self.expresion:
            self.expresion = "0"
        self.actualizar_display()
    
    def cambiar_signo(self):
        """Cambia el signo del número actual"""
        if self.expresion:
            if self.expresion.startswith("-"):
                self.expresion = self.expresion[1:]
            else:
                self.expresion = "-" + self.expresion
            self.actualizar_display()

def main():
    root = tk.Tk()
    app = CalculadoraLlamativa(root)
    
    # Centrar la ventana
    root.eval('tk::PlaceWindow . center')
    
    root.mainloop()

if __name__ == "__main__":
    main()