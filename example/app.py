from datetime import date
from errede_holidays import Holiday
import sys

# Force UTF-8 for stdout if possible
if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

def main():
    today = date.today()
    current_year = today.year
    
    print(f"🇩🇴 Feriados de la República Dominicana ({current_year}) 🇩🇴")
    print("-" * 65)
    print(f"{'Fecha Original':<15} | {'Fecha Efectiva':<15} | {'Nombre'}")
    print("-" * 65)
    
    holidays = Holiday.get_all(current_year)
    for h in holidays:
        orig = h.original_date.strftime("%b %d, %Y")
        eff = h.effective_date.strftime("%b %d, %Y")
        
        marker = " <== HOY" if h.effective_date == today else ""
        
        description = h.description
        try:
             print(f"{orig:<15} | {eff:<15} | {description}{marker}")
        except UnicodeEncodeError:
             print(f"{orig:<15} | {eff:<15} | {description.encode('ascii', 'replace').decode()}{marker}")
    
    print("-" * 65)

    print(f"\nVerificaciones:")
    is_holiday_flag = is_holiday(today)
    print(f"¿Hoy es feriado? {'Si' if is_holiday_flag else 'No'}")
    
    upcoming = [h for h in holidays if h.effective_date >= today]
    if upcoming:
        next_h = upcoming[0]
        days_left = (next_h.effective_date - today).days
        if days_left == 0:
            print("Si, hoy es feriado")
        else:
            try:
                print(f"El próximo feriado es '{next_h.description}' en {days_left} dias ({next_h.effective_date})")
            except UnicodeEncodeError:
                 print(f"El próximo feriado es '{next_h.description.encode('ascii', 'replace').decode()}' en {days_left} dias ({next_h.effective_date})")

def is_holiday(dt: date) -> bool:
    from errede_holidays.holiday import is_holiday as check_holiday
    return check_holiday(dt)

if __name__ == "__main__":
    main()
