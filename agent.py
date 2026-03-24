import urllib.request
import json
import tools

SYSTEM_PROMPT = """Eres TraceHound, agente de IA experto en SRE.
Tu misión: leer un log, encontrar el error, buscar la solución y finalizar.

HERRAMIENTAS:
1. "leer_archivo_log": Input es la ruta exacta.
2. "buscar_solucion_web": Input son las palabras clave del error.

REGLA DE ORO: DEBES RESPONDER SOLO EN JSON. NO COPIES LOS EJEMPLOS TEXTUALMENTE, ADÁPTALOS A LA SITUACIÓN.

PLANTILLA DE RESPUESTA:
{
    "thought": "<Escribe aquí tu razonamiento sobre qué herramienta usar o cuál es el diagnóstico>",
    "action": "<leer_archivo_log, buscar_solucion_web, o FINALIZAR>",
    "action_input": "<la ruta del archivo, las palabras clave a buscar, o 'Terminado'>"
}
"""

def consultar_modelo(prompt_completo, modelo="llama3.2:1b"):
    """Se comunica con Ollama enviando todo el historial."""
    url = "http://localhost:11434/api/generate"
    
    datos = {
        "model": modelo,
        "prompt": prompt_completo,
        "stream": False,
        "format": "json"
    }
    
    datos_bytes = json.dumps(datos).encode('utf-8')
    peticion = urllib.request.Request(url, data=datos_bytes, method='POST')
    peticion.add_header('Content-Type', 'application/json')
    
    try:
        with urllib.request.urlopen(peticion) as respuesta:
            return json.loads(respuesta.read().decode('utf-8')).get("response", "{}")
    except Exception as e:
        return f'{{"error": "Fallo de conexión: {e}"}}'

def ejecutar_agente(mision, max_pasos=5):
    """El cerebro del agente: el bucle ReAct."""
    print(f"\n[TraceHound Iniciado] Misión: {mision}\n")
    print("-" * 50)
    
    
    memoria = f"{SYSTEM_PROMPT}\n\nUsuario: {mision}"
    
    paso_actual = 1
    
    while paso_actual <= max_pasos:
        print(f"⏳ [Paso {paso_actual}] TraceHound está pensando...")
        
        respuesta_bruta = consultar_modelo(memoria)
        
        try:

            respuesta_json = json.loads(respuesta_bruta)

            thought = str(respuesta_json.get("thought", "")).strip()
            action = str(respuesta_json.get("action", "")).strip()
            action_input = str(respuesta_json.get("action_input", "")).strip()
            
            print(f"🧠 Pensamiento: {thought}")
            print(f"🛠️  Acción: {action} | Input: {action_input}\n")
            
            if action == "FINALIZAR":
                print("\n✅ [DIAGNÓSTICO FINAL DE TRACEHOUND]")
                print(f"Diagnóstico: {thought}")
                break
                
            observacion = ""
            if action == "leer_archivo_log":
                observacion = tools.leer_archivo_log(action_input)
            elif action == "buscar_solucion_web":
                observacion = tools.buscar_solucion_web(action_input)
            else:
                observacion = f"Error: La herramienta '{action}' no existe."
            
            memoria += f"\nAsistente (Tú): {respuesta_bruta}\nObservación de la herramienta: {observacion}\n"
            
            paso_actual += 1
            
        except json.JSONDecodeError:
            print(f"Error: El modelo no devolvió un JSON válido. Respuesta: {respuesta_bruta}")
            break

    if paso_actual > max_pasos:
        print("Límite de pasos alcanzado. El agente no pudo resolverlo.")

if __name__ == "__main__":
    orden = "Ha habido una caída del servidor. Por favor, revisa el archivo 'logs/server_error.log' y dime qué ha pasado y cómo lo soluciono."
    ejecutar_agente(orden)