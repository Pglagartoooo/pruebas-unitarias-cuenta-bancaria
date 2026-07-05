"""
Sistema de Información: Gestión de Cuenta Bancaria
----------------------------------------------------
Software seleccionado para el ejercicio de pruebas unitarias.

Este módulo simula un sistema simple de gestión de cuentas bancarias,
con operaciones de depósito, retiro y consulta de saldo, incluyendo
las validaciones típicas de un sistema real.
"""


class SaldoInsuficienteError(Exception):
    """Se lanza cuando se intenta retirar más dinero del disponible."""
    pass


class MontoInvalidoError(Exception):
    """Se lanza cuando se intenta depositar o retirar un monto <= 0."""
    pass


class CuentaBancaria:
    def __init__(self, titular: str, saldo_inicial: float = 0.0):
        if saldo_inicial < 0:
            raise MontoInvalidoError("El saldo inicial no puede ser negativo.")
        self.titular = titular
        self.saldo = saldo_inicial
        self.historial = []

    def depositar(self, monto: float) -> float:
        if monto <= 0:
            raise MontoInvalidoError("El monto a depositar debe ser mayor a cero.")
        self.saldo += monto
        self.historial.append(("deposito", monto))
        return self.saldo

    def retirar(self, monto: float) -> float:
        if monto <= 0:
            raise MontoInvalidoError("El monto a retirar debe ser mayor a cero.")
        if monto > self.saldo:
            raise SaldoInsuficienteError(
                f"Saldo insuficiente. Saldo actual: {self.saldo}, monto solicitado: {monto}"
            )
        self.saldo -= monto
        self.historial.append(("retiro", monto))
        return self.saldo

    def consultar_saldo(self) -> float:
        return self.saldo
