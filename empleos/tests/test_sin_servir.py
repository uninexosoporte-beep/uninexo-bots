"""Cuando SERVIR no responde, el día no se da por hecho y el aviso sale una sola vez al día."""
import os
import sys
import tempfile
import unittest
from datetime import date
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import almacen  # noqa: E402
import bot  # noqa: E402
import servir  # noqa: E402

HOY = date(2026, 12, 21)


@mock.patch.object(bot, 'log', lambda *_: None)
class SinServir(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.alm = almacen.Almacen(os.path.join(self.tmp.name, 'e.sqlite'))
        self.tg = mock.Mock()

    def tearDown(self):
        self.alm.cerrar()
        self.tmp.cleanup()

    def test_un_dia_sin_servir_no_molesta_ni_da_el_dia_por_hecho(self):
        self.alm.poner_meta('ultima_corrida', '2026-12-20')
        bot.avisar_sin_servir(self.alm, self.tg, HOY)
        self.tg.enviar.assert_not_called()
        self.assertEqual(self.alm.meta('ultima_corrida'), '2026-12-20')

    def test_tras_dos_dias_avisa_una_sola_vez_al_dia(self):
        self.alm.poner_meta('ultima_corrida', '2026-12-19')
        bot.avisar_sin_servir(self.alm, self.tg, HOY)
        bot.avisar_sin_servir(self.alm, self.tg, HOY)
        self.assertEqual(self.tg.enviar.call_count, 1)

    def test_sin_internet_no_esta_disponible(self):
        with mock.patch('urllib.request.urlopen', side_effect=OSError('sin red')):
            self.assertFalse(servir.disponible())


if __name__ == '__main__':
    unittest.main()
