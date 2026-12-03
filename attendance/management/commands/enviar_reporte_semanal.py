from django.core.management.base import BaseCommand, CommandError
from django.utils import timezone
from attendance.utils import generar_reporte_semanal


class Command(BaseCommand):
    help = (
        'Envía el reporte semanal de asistencia los lunes, '
        'cubriendo la semana anterior completa (lunes a domingo)'
    )

    def add_arguments(self, parser):
        parser.add_argument(
            '--forzar', action='store_true',
            help='Envía el reporte aunque hoy no sea lunes (reporta la última semana completa)',
        )

    def handle(self, *args, **options):
        ahora = timezone.localtime(timezone.now())

        # Verificar si es lunes (weekday = 0)
        if ahora.weekday() != 0 and not options['forzar']:
            self.stdout.write(self.style.WARNING('Hoy no es lunes. El reporte semanal se envía los lunes.'))
            return

        self.stdout.write('Generando reporte semanal...')
        resultado = generar_reporte_semanal(fecha_referencia=ahora.date())

        if resultado.exitoso:
            self.stdout.write(self.style.SUCCESS(
                f'Reporte semanal enviado exitosamente ({resultado.periodo_descripcion})'
            ))
        else:
            raise CommandError(f'Error al enviar reporte semanal: {resultado.error}')
