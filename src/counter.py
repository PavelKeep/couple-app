from datetime import date


def count_days(start_date):
    """Количество дней с начала отношений."""
    if start_date is None:
        return 0

    today = date.today()

    if start_date > today:
        raise ValueError("Дата начала отношений находится в будущем")

    return (today - start_date).days
