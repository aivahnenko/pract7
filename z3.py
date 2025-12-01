drink = input('Введите номер или название: ')
porcij=str(input('введите количество порций: '))
sale=str(input('введите код скидки (если его нет поставьте -): '))

# Добавляем переменные по умолчанию
money = 0
ima = 'неизвестный напиток'

match drink:
    case '1' | 'кофе':  # Добавляем кавычки для чисел
        money= 120
        ima = 'кофе☕️'
    case '2' | 'чай':
        money = 80
        ima = 'чай🫖'
    case '3' | 'сок':
        money = 100
        ima = 'сок🧃'
    case '4' | 'вода':
        money = 50
        ima = 'вода🧊'
    case '5' | 'лимонад🥤':
        money = 90
        ima = 'лимонад'

# Добавляем переменные для порций
moneyp = 0
text = '0 порций'

match porcij:
    case '1':
        moneyp=money
        text='1️⃣ порция'
    case '2':
        moneyp=money*2
        text='2️⃣ порции'
    case '3':
        moneyp=money*3
        text='3️⃣ порции'
    case '4':
        moneyp=money*4
        text='4️⃣ порции'
    case '5':
        moneyp=money*5
        text='5️⃣ порций'
    case '6':
        moneyp=money*6
        text='6️⃣ порций'
    case _:
        text='введено слишком большое количество порций'
match sale:
    case 'RETIREE':
        sall='50%'
        moneyt=moneyp-0,5
    case 'STUDENT':
        sall='20%'
        moneyt=moneyp-0,8
    case '-':
        sall=0
        moneyt=moneyp
    case _:
        sall='ошибка'
print("╔══════════════════════╗")
print("║    КВИТАНЦИИ КАФЕ    ║")
print("╚══════════════════════╝")
print(f'Вы выбрали: {ima}')
print(f'цена за одну порцию: {money}')
print(f'количество порций: {text}')
print(f'итоговая сумма: {moneyp}')
print(f'ваша скидка: {sall}')
print("══════════════════════")
print(f'    к оплате: {moneyt}')
print("══════════════════════")



