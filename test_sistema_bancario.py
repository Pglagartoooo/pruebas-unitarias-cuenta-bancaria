import unittest
from sistema_bancario import (
    CuentaBancaria,
    SaldoInsuficienteError,
    MontoInvalidoError,
)


class TestSistemaBancario(unittest.TestCase):

    def setUp(self):
        """Se ejecuta antes de cada prueba: crea una cuenta con saldo inicial de 100."""
        self.cuenta = CuentaBancaria(titular="Juan Pérez", saldo_inicial=100.0)

    # Prueba 1:
    def test_deposito_exitoso(self):
        nuevo_saldo = self.cuenta.depositar(50)
        self.assertEqual(nuevo_saldo, 150.0)
        self.assertEqual(self.cuenta.consultar_saldo(), 150.0)

    # Prueba 2: 
    def test_retiro_con_fondos_insuficientes(self):
        with self.assertRaises(SaldoInsuficienteError):
            self.cuenta.retirar(500)
        # El saldo no debe haber cambiado tras el intento fallido
        self.assertEqual(self.cuenta.consultar_saldo(), 100.0)

    # Prueba 3: 
    def test_deposito_monto_invalido(self):
        with self.assertRaises(MontoInvalidoError):
            self.cuenta.depositar(-20)
        with self.assertRaises(MontoInvalidoError):
            self.cuenta.depositar(0)


if __name__ == "__main__":
    unittest.main()
