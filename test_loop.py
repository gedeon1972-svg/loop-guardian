import subprocess
import time
import os

# Limpiamos la memoria antes de empezar la prueba
if os.path.exists(".guardian_state.json"):
    os.remove(".guardian_state.json")

print("--- INICIANDO SIMULADOR DE AGENTE IA ---")
error_simulado = "SyntaxError: unexpected EOF while parsing (line 42)"

for intento in range(1, 5):
    print(f"\n🤖 [Agente] Escribiendo código... Intento {intento}")
    print(f"💻 [Consola] Fallo: {error_simulado}")
    time.sleep(1)
    
    # El agente llama al guardian antes de seguir
    resultado = subprocess.run(["python", "guardian.py", "3", error_simulado])
    
    if resultado.returncode == 1:
        print(f"\n🎯 [ÉXITO DEL TEST] El Guardian cortó el bucle infinito en el intento {intento}.")
        print("El dinero está a salvo. Prueba superada.")
        break