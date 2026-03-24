import os

def leer_archivo_log(ruta_archivo):
    """
    Lee el contenido de un archivo de log.
    Si el archivo es muy grande, devuelve solo los últimos 2000 caracteres
    para no saturar la memoria del modelo local.
    """
    print(f"\n[SISTEMA] Ejecutando herramienta: leyendo {ruta_archivo}...")
    
    if not os.path.exists(ruta_archivo):
        return f"Error: El archivo {ruta_archivo} no existe."
    
    try:
        with open(ruta_archivo, 'r', encoding='utf-8') as f:
            contenido = f.read()
            return contenido[-2000:] 
    except Exception as e:
        return f"Error al leer el archivo: {e}"

def buscar_solucion_web(consulta):
    """
    Simula una búsqueda en internet de un error técnico.
    Analiza la consulta y devuelve una posible solución.
    """
    print(f"\n[SISTEMA] Ejecutando herramienta: buscando en la web '{consulta}'...")
    
    consulta_lower = consulta.lower()
    
    if "postgresql" in consulta_lower and "timeout" in consulta_lower:
        return """[StackOverflow Top Answer]: 
        El error 'Connection timed out' en PostgreSQL (puerto 5432) suele ocurrir por 3 motivos:
        1. El servidor de la Base de Datos está apagado.
        2. El Firewall (ej. ufw/iptables) está bloqueando el puerto 5432.
        3. El archivo de configuración 'pg_hba.conf' no permite conexiones desde tu IP.
        Solución sugerida: Haz ping a la IP y revisa las reglas del firewall del servidor."""
    else:
        return "Resultados de búsqueda: Asegúrate de buscar el código de error exacto y el lenguaje o servicio que lo produce."