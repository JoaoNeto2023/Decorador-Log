# decoradores.py

def Log(func):
    """Decorador que imprime quando um método é executado."""
    def wrapper(*args, **kwargs):
        print(f"[LOG] Executando {func.__name__}...")
        resultado = func(*args, **kwargs)
        print(f"[LOG] {func.__name__} finalizado.")
        return resultado
    return wrapper

class Calculadora:
    @Log
    def soma(self, a, b):
        return a + b

    @Log
    def multiplicacao(self, a, b):
        return a * b

if __name__ == "__main__":
    calc = Calculadora()
    print(calc.soma(3, 4))         # Saída: 7 com logs
    print(calc.multiplicacao(5, 6)) # Saída: 30 com logs
