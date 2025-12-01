kode=str(input('введите ваш код (pending, processing, shipped, delivered, cancelled) '))
match kode:
    case 'pending':
        status='в ожидании ⏰'
        text='ваш заказ ожидает обработку'
        time = '11-9 дней'
        rec='Следите за уведомлениями о доставке'
    case 'processing':
        status='в обработке 🤔 '
        text = 'ваш заказ находится в обработке'
        time = '8-6 дней'
        rec = 'Следите за уведомлениями о доставке'
    case 'shipped':
        status='отправлено ✈️ '
        text = 'ваш заказ находится в пути к вам'
        time = '2-5 дней'
        rec = 'Следите за уведомлениями о доставке'
    case 'delivered':
        status = 'доставлено 📬'
        text = 'ваш заказ находится в ПВЗ'
        time='0 дней'
        rec = 'Скорее заберите заказ'
    case 'cancelled':
        status = 'отменено ❌'
        text = 'вы отменили ваш заказ'
        time = '-'
        rec = 'Закажите товар еще раз'
    case _:
        stt='❌ ошибка! Неизвестный статус "invalid_statuse"'
        st='Доступные статусы: pending, processing, shipped, delivered, cancelled'
print("╔══════════════════════╗")
print("║ СТАТУС ВАШЕГО ЗАКАЗА ║")
print("╚══════════════════════╝")
match kode:
    case 'pending'| 'processing'| 'shipped'| 'delivered'| 'cancelled':
        print(f'Статус:{status}')
        print(f'Описание:{text}')
        print(f'Примерное время:{time}')
        print(f'Рекомендация:{rec}')
    case _:
        print(stt)
        print(st)



