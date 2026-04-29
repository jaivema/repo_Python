# pylint: disable=undefined-variable

# CONCEPTUAL: Este test de integración verifica el flujo completo de generación de un reporte de usuario, desde la obtención de datos hasta la creación del reporte final.
# Se asegura de que los diferentes módulos interactúen correctamente y que el resultado final
#  sea el esperado.

# Test de Integración conceptual
def test_flujo_completo_reporte_usuario():             # pylint: disable=missing-function-docstring

    # 1. PREPARACIÓN: Usamos una base de datos de prueba o un 'mock'
    db_mock = setup_database_mock_with_user("Ana")     # pyright: ignore[reportUndefinedVariable]

    # 2. EJECUCIÓN: Llamamos a las funciones de diferentes módulos
    user_data = get_user_from_db(db_mock, 101)         # pyright: ignore[reportUndefinedVariable]
    report = create_user_report(user_data)             # pyright: ignore[reportUndefinedVariable]

    # 3. ASERCIÓN: Verificamos el resultado final
    self.assertIn("Nombre: Ana", report)               # pyright: ignore[reportUndefinedVariable]
    self.assertIn("ID: 101", report)                   # pyright: ignore[reportUndefinedVariable]
    self.assertIn("Estado: Activo", report)            # pyright: ignore[reportUndefinedVariable]