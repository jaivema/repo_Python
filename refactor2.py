# Refactorización de código para mejorar la legibilidad y mantenibilidad

def filtrar_usuarios_activos_recientes(lista_usuarios):
    """Filtra una lista de usuarios, devolviendo solo los activos recientemente."""
    usuarios_filtrados = []
    for usuario in lista_usuarios:
        if usuario['activo'] and usuario['ultimo_login_hace_dias'] < 30:
            usuarios_filtrados.append(usuario)
    return usuarios_filtrados

def formatear_reporte(lista_usuarios_activos):
    """Toma una lista de usuarios y devuelve un string de reporte formateado."""
    if not lista_usuarios_activos:
        return "No hay usuarios activos para reportar."

    lineas_reporte = ["--- Reporte de Usuarios Activos ---"]
    for usuario in lista_usuarios_activos:
        lineas_reporte.append(f"Nombre: {usuario['nombre']}, Email: {usuario['email']}")
        lineas_reporte.append(f"--- Total de usuarios activos: {len(lista_usuarios_activos)} ---")
    return "\n".join(lineas_reporte)

usuarios = [
    {'nombre': 'Ana', 'email': 'ana@a.com', 'activo': True, 'ultimo_login_hace_dias': 5},
    {'nombre': 'Luis', 'email': 'luis@l.com', 'activo': False, 'ultimo_login_hace_dias': 10},
    {'nombre': 'Pedro', 'email': 'pedro@p.com', 'activo': True, 'ultimo_login_hace_dias': 45}
]

# El flujo principal ahora es declarativo y legible
usuarios_activos = filtrar_usuarios_activos_recientes(usuarios)
reporte_final = formatear_reporte(usuarios_activos)
print(reporte_final)