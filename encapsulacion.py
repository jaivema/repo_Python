class CuentaBancaria:
 
 # Constructor
 def __init__(self, titular):
  self.titular = titular
  self._saldo = 0.0 # Atributo "protegido(guión bajo)" (convención)

 def depositar(self, cantidad):
  if cantidad > 0:
    self._saldo += cantidad
    print("Depósito realizado.")
 
 # Método público (Getter) para acceder al saldo de forma segura
 def obtener_saldo(self):
  return self._saldo

cuenta = CuentaBancaria("Juan")

# ❌Mal (rompe la encapsulación, aunque Python lo permite)
# cuenta._saldo = 1000000

# ✅Bien (usando la interfaz pública):
cuenta.depositar(100)
print(cuenta.obtener_saldo())