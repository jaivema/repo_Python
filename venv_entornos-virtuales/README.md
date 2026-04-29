# Instrucciones de instalación del entorno virtual `venv`

Este proyecto muestra el flujo basico para trabajar con un entorno virtual de Python y gestionar dependencias.

## 1. Crear entorno virtual

Desde la raiz del proyecto:

```bash
python -m venv .venv
```

## 2. Activar entorno virtual

En Windows (PowerShell o CMD):

```bash
.venv\Scripts\activate
```

En macOS/Linux:

```bash
source .venv/bin/activate
```

## 3. Instalar paquetes

Opcional: actualizar `pip` antes de instalar librerias.

```bash
python -m pip install --upgrade pip
```

Instalar `requests`:

```bash
pip install requests
```

## 4. Ver paquetes instalados

```bash
pip list
```

## 5. Congelar dependencias en `requirements.txt`

```bash
pip freeze > requirements.txt
```

## 6. Instalar desde `requirements.txt`

```bash
pip install -r requirements.txt
```

## 7. Desactivar entorno virtual

```bash
deactivate
```
