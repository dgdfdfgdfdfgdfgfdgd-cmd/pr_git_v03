def calc_discount(price: float, pct: float) -> float:
    """Рассчитывает итоговую стоимость с учётом скидки в процентах."""
    if price < 0 or not (0 <= pct <= 100):
        raise ValueError("Цена не может быть отрицательной, а скидка должна быть от 0 до 100%")
    return round(price * (1 - pct / 100), 2)


def calc_vat(price: float, rate: float = 20.0) -> float:
    """Рассчитывает сумму НДС по указанной ставке (по умолчанию 20%)."""
    if price < 0 or rate < 0:
        raise ValueError("Цена и ставка НДС не могут быть отрицательными")
    return round(price * (rate / 100), 2)


if __name__ == "__main__":
    base_price = 150.0
    discount_pct = 15.0
    res = calc_discount(base_price, discount_pct)
    print(f"[INFO] Цена со скидкой {discount_pct}%: {res:.2f} руб.")

    vat_amount = calc_vat(res)
    print(f"VAT amount (20%): {vat_amount:.2f}")