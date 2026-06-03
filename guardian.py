import sys
import json
import os

STATE_FILE = ".guardian_state.json"

def load_state():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, 'r') as f:
            return json.load(f)
    return {"attempts": 0, "last_error": ""}

def save_state(state):
    with open(STATE_FILE, 'w') as f:
        json.dump(state, f)

def run_guardian():
    if len(sys.argv) < 3:
        print("❌ Error: Faltan parámetros.")
        sys.exit(1)

    max_attempts = int(sys.argv[1])
    current_error = sys.argv[2][:100]

    state = load_state()

    if current_error == state["last_error"]:
        state["attempts"] += 1
    else:
        state["attempts"] = 1
        state["last_error"] = current_error

    save_state(state)

    print(f"⚠️ [LoopGuardian] Este error se ha repetido {state['attempts']} vez/veces.")

    if state["attempts"] >= max_attempts:
        print("🛑 [FREEZE] ¡ALERTA! El agente superó el límite de intentos.")
        print("Bloqueando ejecución para salvar tokens.")
        sys.exit(1) # Código 1 = Freno de emergencia activado

    print("✅ [Proceed] Todo en orden. Continuar.")
    sys.exit(0)

if __name__ == "__main__":
    run_guardian()