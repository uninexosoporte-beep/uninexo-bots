"""Solo pasan los títulos que ofrecen algo a lo que se puede postular (casos reales de noviembre y diciembre de 2026)."""
import os
import sys
import unittest
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import clasificar  # noqa: E402
import seleccion  # noqa: E402

RUIDO = [
    'Fiscalía de Prevención del Delito de Huamanga interviene taller mecánico y halla vehículo menor',
    'Siete universitarios de Huancayo ganan becas para especializarse en la mejora del servicio de agua potable',
    'Más de 2700 jóvenes se inscribieron para postular al PEU 2027 del INGEMMET',
    'Embajada del Perú en Japón organiza nueva edición del taller “Pisco is Peru” para bares y restaurantes de Tokio',
    'DNI digital es gratuito y un medio voluntario de identificación',
    'Taller de articulación para impulsar iniciativas de economía circular en las EPS',
    'Pronabec: postulantes a Beca 18 solo pueden llevar DNI, lápiz 2B y borrador al examen nacional de este domingo',
]
OFERTAS = [
    'Hungría ofrece a peruanos becas de pregrado, maestría o doctorado',
    'INGEMMET ofrece 80 becas integrales para jóvenes universitarios en geología y minería',
    'II Edición Formación de Empadronadores para el Recojo de Información de Hogares',
    'OFIS abre inscripciones para la VI edición del curso gratuito sobre focalización de hogares',
    'Charla virtual: ¿Cómo tramitar un certificado de origen para exportar textiles?',
    'Lima 2027 convoca a más voluntarios',
]


class Oferta(unittest.TestCase):
    def test_noticias_fuera(self):
        for t in RUIDO:
            self.assertFalse(clasificar.es_oferta(t), t)

    def test_ofertas_dentro(self):
        for t in OFERTAS:
            self.assertTrue(clasificar.es_oferta(t), t)

    def test_enlace_de_inscripcion(self):
        def pagina(h):
            return f'<a href="https://forms.gle/fuera">x</a><main><a href="{h}">x</a></main>'
        for h in ('https://forms.gle/abc', 'https://peu.ingemmet.gob.pe/inscripcion', 'https://www.oefa.gob.pe/peu2027/'):
            self.assertTrue(clasificar.tiene_enlace_inscripcion(pagina(h)), h)
        for h in ('https://www.gob.pe/oefa', 'https://wa.me/?text=x.gob.pe', 'https://bit.ly/abc', 'https://cec.sedetc.gob.pe/afiche.pdf', 'https://falso-gob.pe.com/x'):
            self.assertFalse(clasificar.tiene_enlace_inscripcion(pagina(h)), h)

    def test_solo_lo_completo_se_publica_solo(self):
        hoy = date(2026, 12, 21)
        c = {'slug': 'oefa', 'fechaLimite': '2026-12-30', 'inscripcion': False}
        self.assertTrue(seleccion.se_publica_solo(c, hoy))  # sin enlace de inscripción también (21/12)
        for k, v in (('slug', ''), ('fechaLimite', None), ('fechaLimite', '2026-12-21'), ('fechaLimite', '2027-09-01')):
            self.assertFalse(seleccion.se_publica_solo({**c, k: v}, hoy), (k, v))


if __name__ == '__main__':
    unittest.main()
