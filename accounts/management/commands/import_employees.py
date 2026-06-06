import pandas as pd
from django.core.management.base import BaseCommand, CommandError
from accounts.models import Employee


class Command(BaseCommand):
    help = 'Import employees from Excel file. Required columns: Employee Name, Employee ID, Grade, Leave Taken'

    def add_arguments(self, parser):
        parser.add_argument('--file', type=str, required=True)

    def handle(self, *args, **options):
        file_path = options['file']
        try:
            df = pd.read_excel(file_path)
        except Exception as exc:
            raise CommandError(f'Could not read Excel file: {exc}')

        df.columns = [str(col).strip() for col in df.columns]
        required = ['Employee Name', 'Employee ID', 'Grade', 'Leave Taken']
        missing = [col for col in required if col not in df.columns]
        if missing:
            raise CommandError(f'Missing columns in Excel: {missing}. Found columns: {list(df.columns)}')

        count = 0
        for _, row in df.iterrows():
            employee_id = str(row['Employee ID']).strip()
            if not employee_id or employee_id.lower() == 'nan':
                continue
            leave_taken = row.get('Leave Taken', 0)
            try:
                leave_taken = float(leave_taken) if pd.notna(leave_taken) else 0
            except Exception:
                leave_taken = 0

            Employee.objects.update_or_create(
                employee_id=employee_id,
                defaults={
                    'name': str(row['Employee Name']).strip(),
                    'grade': str(row['Grade']).strip(),
                    'leave_taken': leave_taken,
                }
            )
            count += 1

        self.stdout.write(self.style.SUCCESS(f'Imported/updated {count} employees successfully.'))
