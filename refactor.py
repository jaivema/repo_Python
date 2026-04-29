def generar_reporte_usuario(lista_usuarios):
    # Esta función obtiene usuarios, filtra los activos y formatea un reporte
    reporte = "--- Reporte de Usuarios Activos ---\n"
    activos = 0
    for u in lista_usuarios:
        # La lógica de filtrado está mezclada
        if u['activo'] == True and u['ultimo_login_hace_dias'] < 30:
            # La lógica de formato está mezclada
            reporte += f"Nombre: {u['nombre']}, Email: {u['email']}\n"
            activos += 1
    reporte += f"--- Total de usuarios activos: {activos} ---\n"
    return reporte

# Ejemplo de datos
usuarios = [
    {'nombre': 'Ana', 'email': 'ana@a.com', 'activo': True, 'ultimo_login_hace_dias': 5},
    {'nombre': 'Luis', 'email': 'luis@l.com', 'activo': False, 'ultimo_login_hace_dias': 10},
    {'nombre': 'Pedro', 'email': 'pedro@p.com', 'activo': True, 'ultimo_login_hace_dias': 45}
]
print(generar_reporte_usuario(usuarios))