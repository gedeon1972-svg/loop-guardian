# 🛑 LoopGuardian para OpenCode

**Detén el sangrado de tokens. Ponle un freno de mano a tu agente de IA.**

Los agentes autónomos (como OpenCode) son increíbles, hasta que se quedan atrapados en un bucle infinito intentando corregir un error de sintaxis y te gastan $40 dólares en la API de OpenAI mientras duermes.

**LoopGuardian** es un Skill liviano que audita la ejecución de tu agente en tiempo real. Si detecta que la IA está cometiendo exactamente el mismo error 3 veces seguidas, congela la ejecución automáticamente.

## 🚀 ¿Por qué necesitas esto?
* 💰 **Protege tu billetera:** Corta de raíz los bucles de razonamiento infinitos.
* 🛡️ **Freno de emergencia algorítmico:** Actúa antes de que el agente arruine tu repositorio.
* ⚡ **Cero dependencias pesadas:** Escrito en Python puro, ejecución en milisegundos.

## 🛠️ Cómo usarlo
Añade este paso en tu flujo de trabajo de GitHub Actions (`.github/workflows/tu-agente.yml`), justo después de que tu agente falle:

```yaml
- name: Proteger contra bucles
  uses: TU_USUARIO_DE_GITHUB/loop-guardian-skill@v1
  with:
    max_attempts: '3'
    error_output: ${{ steps.agente.outputs.error }}