print("Mi primer entorno virtual Python + '\n")
comando_env = "python -m venv .venv"
macOS_Linux_active="source venv/bin/activate"

print("\n")

print("VENV Es un espacio propio para instalar librerías (paquetes)\n")

print("##### INSTRUCCIONES #####")
print("Abre terminal en la raiz del proyecto")
print("Le dices a python que ejecute el módulo venv y cree una carpeta llamada 'venv'")
print(comando_env + '\n')

print("Activar el entorno virtual cuando trabajes")
windows_active="venv\Scripts\\activate"
print(windows_active + '\n')

print("Desactivarlo cuando termines de trabajar")
desactivarlo="deactivate"
print(desactivarlo + '\n')

print("Instalación del paquete requests")
print("- puede que sea necesario actualizar pip con un upgrade")
requests="pip install requests"
print(requests + '\n')

print("Ver paquetes instalados")
pip_list="pip list"
print(pip_list + '\n')


print("Congelar el entorno y crear el archivo crear el archivo de requerimientos")
freeze="pip freeze > requirements.txt"
print(freeze + '\n')
print("Ya tienes una copia autocontenida del intérprete de tu Python")

print("Instala todos los paquetes incluidas en el archivo de requisitos.txt")
requirements="pip install -r requirements.txt"
print(requirements + '\n')
print('\n')