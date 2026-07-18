# Mal: pegar transcripción literal
prompt = f"Transcripción: {transcript_5000_palabras}\n\nResume:"

# Bien: comprimir primero y dar formato denso
prompt = f"Resumen por temas:\n{resumen_estructurado}\n\nGenera respuesta en JSON."