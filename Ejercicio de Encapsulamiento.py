class CuentaBancaria:
    def __init__(self, titular, saldo_inicial=0):
        self.titular = titular
        self.__saldo = saldo_inicial

    def depositar(self, monto):
        if monto > 0:
            self.__saldo += monto
            print(f"Depósito exitoso. Saldo actual: {self.__saldo}")
        else:
            print("Monto inválido")

    def retirar(self, monto):
        if 0 < monto <= self.__saldo:
            self.__saldo -= monto
            print(f"Retiro exitoso. Saldo actual: {self.__saldo}")
        else:
            print("Fondos insuficientes o monto inválido")

    def mostrar_saldo(self):
        print(f"Saldo actual: {self.__saldo}")



cuenta = CuentaBancaria("Pedro", 1000)
cuenta.mostrar_saldo()
cuenta.depositar(500)
cuenta.retirar(300)
cuenta.mostrar_saldo()
