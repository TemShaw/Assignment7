price_coffee = 120 #1
price_tea = 80 #2
price_juice = 100 #3
price_water = 50 #4
price_lemonade = 90 #5
coupon_student = 0.8
coupon_elderly = 0.75
coupon_military = 0.8
total_price = 0
savings = 0
coupon = None

ordered_drink, ordered_amount, coupon = map(str, input("""Введите номер или название напитка, их количество, и скидочный купон, если он имееется, или '_', если нет. 
Вводите данные через пробел: """).split())
try:
    ordered_amount = int(ordered_amount)
    if ordered_amount > 0:
        if ordered_amount == 1:
            declension = 'порция'
        elif 1 < ordered_amount < 5:
            declension = 'порции'
        else:
            declension = 'порций'
        match coupon:
            case 'STUDENT' | 'student':
                match ordered_drink:
                    case 'coffee' | '1':
                        total_price = price_coffee * ordered_amount
                        savings = total_price - total_price * coupon_student
                        to_pay = total_price * coupon_student
                        print(f"""
                                         ⌈‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾⌉
                                         |    ☕    Квитанция Кафе    ☕    |
                                         ⌊__________________________________⌋
        
                                         Товар: Кофе ☕
                                         Цена за порцию: {price_coffee} руб
                                         Количество: {ordered_amount} {declension}
                                         Сумма: {total_price} руб
        
                                         Скидка '{coupon}' (20%): -{savings}руб
                                         =====================================
                                         💰 К оплате: {to_pay} руб
                                         =====================================""")
                    case 'tea' | '2':
                        total_price = price_tea * ordered_amount
                        savings = total_price - total_price * coupon_student
                        to_pay = total_price * coupon_student
                        print(f"""
                        
                                         ⌈‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾⌉
                                         |    🍵    Квитанция Кафе    🍵    |
                                         ⌊__________________________________⌋
        
                                         Товар: Чай 🍵
                                         Цена за порцию: {price_tea} руб
                                         Количество: {ordered_amount} {declension}
                                         Сумма: {total_price} руб
        
                                         Скидка '{coupon}' (20%): -{savings}руб
                                         =====================================
                                         💰 К оплате: {to_pay} руб
                                         =====================================""")
                    case 'juice' | '3':
                        total_price = price_juice * ordered_amount
                        savings = total_price - total_price * coupon_student
                        to_pay = total_price * coupon_student
                        print(f"""
        
                                         ⌈‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾⌉
                                         |    🧃    Квитанция Кафе    🧃     |
                                         ⌊__________________________________⌋
        
                                         Товар: Сок 🧃
                                         Цена за порцию: {price_juice} руб
                                         Количество: {ordered_amount} {declension}
                                         Сумма: {total_price} руб
        
                                         Скидка '{coupon}' (20%): -{savings}руб
                                         =====================================
                                         💰 К оплате: {to_pay} руб
                                         =====================================""")
                    case 'water' | '4':
                        total_price = price_water * ordered_amount
                        savings = total_price - total_price * coupon_student
                        to_pay = total_price * coupon_student
                        print(f"""
        
                                         ⌈‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾⌉
                                         |    💧    Квитанция Кафе    💧     |
                                         ⌊__________________________________⌋
        
                                         Товар: Вода 💧
                                         Цена за порцию: {price_water} руб
                                         Количество: {ordered_amount} {declension}
                                         Сумма: {total_price} руб
        
                                         Скидка '{coupon}' (20%): -{savings}руб
                                         =====================================
                                         💰 К оплате: {to_pay} руб
                                         =====================================""")
                    case 'lemonade' | '5':
                        total_price = price_lemonade * ordered_amount
                        savings = total_price - total_price * coupon_student
                        to_pay = total_price * coupon_student
                        print(f"""
        
                                         ⌈‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾⌉
                                         |    🥤    Квитанция Кафе    🥤    |
                                         ⌊__________________________________⌋
        
                                         Товар: Лимонад 🥤
                                         Цена за порцию: {price_lemonade} руб
                                         Количество: {ordered_amount} {declension}
                                         Сумма: {total_price} руб
        
                                         Скидка '{coupon}' (20%): -{savings}руб
                                         =====================================
                                         💰 К оплате: {to_pay} руб
                                         =====================================""")
                    case _:
                        print(f"""
        
                                         ⌈‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾⌉
                                         |    ❌    Квитанция Кафе    ❌    |
                                         ⌊__________________________________⌋
        
                                         Такого напитка нет в меню.""")
            case 'ELDERLY' | 'elderly':
                match ordered_drink:
                    case 'coffee' | '1':
                        total_price = price_coffee * ordered_amount
                        savings = total_price - total_price * coupon_elderly
                        to_pay = total_price * coupon_elderly
                        print(f"""
                                         ⌈‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾⌉
                                         |    ☕    Квитанция Кафе    ☕    |
                                         ⌊__________________________________⌋
        
                                         Товар: Кофе ☕
                                         Цена за порцию: {price_coffee} руб
                                         Количество: {ordered_amount} {declension}
                                         Сумма: {total_price} руб
        
                                         Скидка '{coupon}' (25%): -{savings}руб
                                         =====================================
                                         💰 К оплате: {to_pay} руб
                                         =====================================""")
                    case 'tea' | '2':
                        total_price = price_tea * ordered_amount
                        savings = total_price - total_price * coupon_elderly
                        to_pay = total_price * coupon_elderly
                        print(f"""
        
                                         ⌈‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾⌉
                                         |    🍵    Квитанция Кафе    🍵    |
                                         ⌊__________________________________⌋
        
                                         Товар: Чай 🍵
                                         Цена за порцию: {price_tea} руб
                                         Количество: {ordered_amount} {declension}
                                         Сумма: {total_price} руб
        
                                         Скидка '{coupon}' (25%): -{savings}руб
                                         =====================================
                                         💰 К оплате: {to_pay} руб
                                         =====================================""")
                    case 'juice' | '3':
                        total_price = price_juice * ordered_amount
                        savings = total_price - total_price * coupon_elderly
                        to_pay = total_price * coupon_elderly
                        print(f"""
        
                                         ⌈‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾⌉
                                         |    🧃    Квитанция Кафе    🧃     |
                                         ⌊__________________________________⌋
        
                                         Товар: Сок 🧃
                                         Цена за порцию: {price_juice} руб
                                         Количество: {ordered_amount} {declension}
                                         Сумма: {total_price} руб
        
                                         Скидка '{coupon}' (25%): -{savings}руб
                                         =====================================
                                         💰 К оплате: {to_pay} руб
                                         =====================================""")
                    case 'water' | '4':
                        total_price = price_water * ordered_amount
                        savings = total_price - total_price * coupon_elderly
                        to_pay = total_price * coupon_elderly
                        print(f"""
        
                                         ⌈‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾⌉
                                         |    💧    Квитанция Кафе    💧     |
                                         ⌊__________________________________⌋
        
                                         Товар: Вода 💧
                                         Цена за порцию: {price_water} руб
                                         Количество: {ordered_amount} {declension}
                                         Сумма: {total_price} руб
        
                                         Скидка '{coupon}' (25%): -{savings}руб
                                         =====================================
                                         💰 К оплате: {to_pay} руб
                                         =====================================""")
                    case 'lemonade' | '5':
                        total_price = price_lemonade * ordered_amount
                        savings = total_price - total_price * coupon_elderly
                        to_pay = total_price * coupon_elderly
                        print(f"""
        
                                         ⌈‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾⌉
                                         |    🥤    Квитанция Кафе    🥤    |
                                         ⌊__________________________________⌋
        
                                         Товар: Лимонад 🥤
                                         Цена за порцию: {price_lemonade} руб
                                         Количество: {ordered_amount} {declension}
                                         Сумма: {total_price} руб
        
                                         Скидка '{coupon}' (25%): -{savings}руб
                                         =====================================
                                         💰 К оплате: {to_pay} руб
                                         =====================================""")
                    case _:
                        print(f"""
        
                                         ⌈‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾⌉
                                         |    ❌    Квитанция Кафе    ❌    |
                                         ⌊__________________________________⌋
        
                                         Такого напитка нет в меню.""")
            case 'MILITARY' | 'military':
                match ordered_drink:
                    case 'coffee' | '1':
                        total_price = price_coffee * ordered_amount
                        savings = total_price - total_price * coupon_military
                        to_pay = total_price * coupon_military
                        print(f"""
                                         ⌈‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾⌉
                                         |    ☕    Квитанция Кафе    ☕    |
                                         ⌊__________________________________⌋
        
                                         Товар: Кофе ☕
                                         Цена за порцию: {price_coffee} руб
                                         Количество: {ordered_amount} {declension}
                                         Сумма: {total_price} руб
        
                                         Скидка '{coupon}' (20%): -{savings}руб
                                         =====================================
                                         💰 К оплате: {to_pay} руб
                                         =====================================""")
                    case 'tea' | '2':
                        total_price = price_tea * ordered_amount
                        savings = total_price - total_price * coupon_military
                        to_pay = total_price * coupon_military
                        print(f"""
        
                                         ⌈‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾⌉
                                         |    🍵    Квитанция Кафе    🍵    |
                                         ⌊__________________________________⌋
        
                                         Товар: Чай 🍵
                                         Цена за порцию: {price_tea} руб
                                         Количество: {ordered_amount} {declension}
                                         Сумма: {total_price} руб
        
                                         Скидка '{coupon}' (20%): -{savings}руб
                                         =====================================
                                         💰 К оплате: {to_pay} руб
                                         =====================================""")
                    case 'juice' | '3':
                        total_price = price_juice * ordered_amount
                        savings = total_price - total_price * coupon_military
                        to_pay = total_price * coupon_military
                        print(f"""
        
                                         ⌈‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾⌉
                                         |    🧃    Квитанция Кафе    🧃     |
                                         ⌊__________________________________⌋
        
                                         Товар: Сок 🧃
                                         Цена за порцию: {price_juice} руб
                                         Количество: {ordered_amount} {declension}
                                         Сумма: {total_price} руб
        
                                         Скидка '{coupon}' (20%): -{savings}руб
                                         =====================================
                                         💰 К оплате: {to_pay} руб
                                         =====================================""")
                    case 'water' | '4':
                        total_price = price_water * ordered_amount
                        savings = total_price - total_price * coupon_military
                        to_pay = total_price * coupon_military
                        print(f"""
        
                                         ⌈‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾⌉
                                         |    💧    Квитанция Кафе    💧     |
                                         ⌊__________________________________⌋
        
                                         Товар: Вода 💧
                                         Цена за порцию: {price_water} руб
                                         Количество: {ordered_amount} {declension}
                                         Сумма: {total_price} руб
        
                                         Скидка '{coupon}' (20%): -{savings}руб
                                         =====================================
                                         💰 К оплате: {to_pay} руб
                                         =====================================""")
                    case 'lemonade' | '5':
                        total_price = price_lemonade * ordered_amount
                        savings = total_price - total_price * coupon_military
                        to_pay = total_price * coupon_military
                        print(f"""
        
                                         ⌈‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾⌉
                                         |    🥤    Квитанция Кафе    🥤    |
                                         ⌊__________________________________⌋
        
                                         Товар: Лимонад 🥤
                                         Цена за порцию: {price_lemonade} руб
                                         Количество: {ordered_amount} {declension}
                                         Сумма: {total_price} руб
        
                                         Скидка '{coupon}' (20%): -{savings}руб
                                         =====================================
                                         💰 К оплате: {to_pay} руб
                                         =====================================""")
                    case _:
                        print(f"""
        
                                         ⌈‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾⌉
                                         |    ❌    Квитанция Кафе    ❌    |
                                         ⌊__________________________________⌋
        
                                         Такого напитка нет в меню.""")
            case _:
                match ordered_drink:
                    case 'coffee' | '1':
                        total_price = price_coffee * ordered_amount
                        to_pay = total_price
                        print(f"""
                                         ⌈‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾⌉
                                         |    ☕    Квитанция Кафе    ☕    |
                                         ⌊__________________________________⌋
        
                                         Товар: Кофе ☕
                                         Цена за порцию: {price_coffee} руб
                                         Количество: {ordered_amount} {declension}
                                         Сумма: {total_price} руб
                                         
                                         =====================================
                                         💰 К оплате: {to_pay} руб
                                         =====================================""")
                    case 'tea' | '2':
                        total_price = price_tea * ordered_amount
                        to_pay = total_price
                        print(f"""
        
                                         ⌈‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾⌉
                                         |    🍵    Квитанция Кафе    🍵    |
                                         ⌊__________________________________⌋
        
                                         Товар: Чай 🍵
                                         Цена за порцию: {price_tea} руб
                                         Количество: {ordered_amount} {declension}
                                         Сумма: {total_price} руб
                                         
                                         =====================================
                                         💰 К оплате: {to_pay} руб
                                         =====================================""")
                    case 'juice' | '3':
                        total_price = price_juice * ordered_amount
                        to_pay = total_price
                        print(f"""
        
                                         ⌈‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾⌉
                                         |    🧃    Квитанция Кафе    🧃     |
                                         ⌊__________________________________⌋
        
                                         Товар: Сок 🧃
                                         Цена за порцию: {price_juice} руб
                                         Количество: {ordered_amount} {declension}
                                         Сумма: {total_price} руб
                                         
                                         =====================================
                                         💰 К оплате: {to_pay} руб
                                         =====================================""")
                    case 'water' | '4':
                        total_price = price_water * ordered_amount
                        to_pay = total_price
                        print(f"""
        
                                         ⌈‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾⌉
                                         |    💧    Квитанция Кафе    💧     |
                                         ⌊__________________________________⌋
        
                                         Товар: Вода 💧
                                         Цена за порцию: {price_water} руб
                                         Количество: {ordered_amount} {declension}
                                         Сумма: {total_price} руб
                                         
                                         =====================================
                                         💰 К оплате: {to_pay} руб
                                         =====================================""")
                    case 'lemonade' | '5':
                        total_price = price_lemonade * ordered_amount
                        to_pay = total_price
                        print(f"""
        
                                         ⌈‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾⌉
                                         |    🥤    Квитанция Кафе    🥤    |
                                         ⌊__________________________________⌋
        
                                         Товар: Лимонад 🥤
                                         Цена за порцию: {price_lemonade} руб
                                         Количество: {ordered_amount} {declension}
                                         Сумма: {total_price} руб
                                         
                                         =====================================
                                         💰 К оплате: {to_pay} руб
                                         =====================================""")
                    case _:
                        print(f"""
        
                                         ⌈‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾⌉
                                         |    ❌    Квитанция Кафе    ❌    |
                                         ⌊__________________________________⌋
        
                                         Такого напитка нет в меню.""")
    else:
        print(f"""
    
                                     ⌈‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾⌉
                                     |    ❌    Квитанция Кафе    ❌    |
                                     ⌊__________________________________⌋
    
                                     Вы ввели недопустимое число.""")
except ValueError:
    print(f"""
    
                                     ⌈‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾⌉
                                     |    ❌    Квитанция Кафе    ❌    |
                                     ⌊__________________________________⌋
    
                                     Вы ввели недопустимое число.""")