# 🐕 TraceHound: Autonomous SRE AI Agent (100% Local)

TraceHound es un Agente Autónomo de Inteligencia Artificial diseñado para tareas de Site Reliability Engineering (SRE) e investigación de logs. 

El objetivo principal de este proyecto es demostrar la construcción de sistemas de IA complejos **desde cero**, priorizando la privacidad de los datos y el control absoluto del código, sin depender de APIs de pago externas ni de frameworks de orquestación de alto nivel que ocultan la lógica subyacente.

## 🎯 Filosofía del Proyecto
Hoy en día es común depender de herramientas como LangChain, LlamaIndex o las APIs de OpenAI para crear agentes. TraceHound toma el camino artesanal:
* **0% OpenAI / Anthropic:** El modelo se ejecuta 100% en local, garantizando que no haya fugas de datos sensibles (ideal para logs de servidores corporativos).
* **0% LangChain / n8n:** El motor de orquestación, el parseo de herramientas y la gestión de memoria están programados a mano en Python puro.
* **0% Dependencias Externas:** Las peticiones HTTP se realizan utilizando la librería estándar `urllib` de Python.

## ✨ Características Técnicas

- **Motor ReAct Custom:** Implementación propia del patrón *Reason + Act*, permitiendo al agente pensar, decidir, actuar y observar en un bucle continuo hasta resolver el problema.
- **Inyección de Herramientas (Tool Use):** El agente es capaz de invocar funciones de Python dinámicamente mediante el parseo estricto de respuestas JSON. Actualmente incluye:
  - `leer_archivo_log`: Lectura y extracción de logs locales.
  - `buscar_solucion_web`: Simulación de búsqueda de conocimiento en foros técnicos.
- **Ingeniería de Prompts Avanzada:** Uso de técnicas como *Few-Shot Prompting* y *Plantillas Abstractas* para mitigar alucinaciones y forzar salidas estructuradas en modelos de lenguaje pequeños (SLMs).
- **Programación Defensiva:** Implementación de sanitización de datos (ej. `.strip()`) y manejo de excepciones en el parseo JSON para evitar bloqueos del sistema ante respuestas inesperadas de la IA.

## 🛠️ Stack Tecnológico
* **Lenguaje:** Python 3 (Librerías estándar: `json`, `urllib`, `os`).
* **Motor LLM:** [Ollama](https://ollama.com/) (Ejecución local).
* **Modelos soportados:** Optimizado para `llama3.2:1b` (para entornos con RAM limitada) o `llama3` (8B) para máxima capacidad de razonamiento.

## 🚀 Cómo ejecutarlo

1. Asegúrate de tener instalado **Ollama** en tu sistema y ejecutándose en segundo plano.
2. Descarga el modelo ligero de Meta:
   ```bash
   ollama pull llama3.2:1b
3. Ejecuta el comando: Python agent.py para iniciar el proyecto
