MESSAGES = {
    'ru': {
        'start_message':
        "<b>Приветствуем вас в Ether OTC – вашей безопасной P2P-платформе!</b>\n\n"
        "<b>✨ Проводите операции купли-продажи любых активов без риска!</b>\n"
        "Будь то Telegram-активы, NFT или криптовалюта – мы гарантируем защиту каждой сделки.\n\n"
        "🔸 Простой и понятный интерфейс кошельков\n"
        "🔸 Выгодная реферальная программа\n\n"
        "Выберите нужный раздел ниже:",
        'add_wallet_button': '💰 Добавить/изменить кошелёк',
        'create_deal_button': '📝 Создать сделку',
        'deposit_button': '📥 Пополнить баланс',
        'withdraw_button': '📤 Вывести баланс',
        'balance_button': '📈 Баланс',
        'referral_button': '🤝 Рефералка',
        'change_lang_button': '🌍 Язык',
        'admin_seller_sent_notification': '🔔 Продавец @{seller_username} подтвердил отправку по сделке #{deal_id}. Ожидается подтверждение получения от покупателя (ID: {buyer_id}). Сумма: {amount} {valute}. Подтвердите успешную сделку через Админ панель в боте.',
        'support_button': '💬 Тех-Поддержка',
        'menu_button': '🏠 В главное меню',
        'deposit_menu_message': 'Выберите способ пополнения баланса:',
        'deposit_ton_button': 'TON',
        # 'deposit_star_button': '⭐️ Stars', # Удалено по запросу пользователя
        'deposit_eth_button': 'ETH',
        # 'deposit_star_message': # Удалено по запросу пользователя
        # "<b>Пополнение через Stars</b>\n\n"
        # "Отправьте боту желаемое количество Stars и бот моментально проведёт конвертацию.\n\n"
        # "⚠️ Минимальная сумма пополнения: 10 Stars. Stars принимаются по курсу 100 Stars = 1 USDT.",
        'deposit_eth_message':
        "<b>Пополнение через ETH (ERC20)</b>\n\n"
        "Отправьте желаемое количество ETH на указанный адрес. После 1-го подтверждения в сети средства автоматически зачислятся на ваш баланс.\n\n"
        "Адрес для пополнения: <code>{deposit_eth_address}</code>\n\n"
        "⚠️ Минимальная сумма пополнения: 0.001 ETH. Курс: 1 ETH = 3000 USDT.",
        'deposit_ton_message':
        "<b>Пополнение через TON</b>\n\n"
        "Отправьте желаемое количество TON на указанный адрес. После 1-го подтверждения в сети средства автоматически зачислятся на ваш баланс.\n\n"
        "Адрес для пополнения: <code>{deposit_ton_address}</code>\n\n"
        "⚠️ Минимальная сумма пополнения: 0.1 TON. Курс: 1 TON = 2 USDT.",
        'enter_amount_message': 'Введите сумму для вывода в {valute}:',
        'select_wallet_message': 'Выберите кошелёк для вывода:',
        'wallet_not_found': '🚫 Кошелек для {valute} не найден. Добавьте его в разделе "💰 Добавить/изменить кошелёк".',
        'wallet_deleted': '✅ Кошелёк для {valute} удален.',
        'select_currency_for_wallet': 'Выберите валюту, для которой хотите добавить/изменить кошелек:',
        'add_wallet_ton_button': 'TON',
        'add_wallet_eth_button': 'ETH',
        # 'add_wallet_star_button': '⭐️ Stars', # Удалено по запросу пользователя
        'enter_ton_wallet_message': 'Введите TON кошелек:',
        'enter_eth_wallet_message': 'Введите ETH кошелек (ERC20):',
        # 'enter_star_wallet_message': 'Введите Star ID (или любое другое ID):', # Удалено по запросу пользователя
        'wallet_updated': '✅ Кошелек для {valute} успешно обновлен.',
        'deposit_request_sent': '✅ Запрос на пополнение на сумму {amount} {valute} отправлен. Ожидайте подтверждения от Администратора.',
        'withdraw_request_sent': '✅ Запрос на вывод на сумму {amount} {valute} отправлен. Ожидайте подтверждения от Администратора.',
        'admin_deposit_confirm_message': '✅ Пополнение на сумму {amount} {valute} подтверждено. Средства зачислены на ваш баланс.',
        'admin_deposit_reject_message': '🚫 Пополнение на сумму {amount} {valute} отклонено.',
        'admin_withdraw_confirm_message': '✅ Вывод на сумму {amount} {valute} подтвержден. Средства отправлены на ваш кошелек.',
        'admin_withdraw_reject_message': '🚫 Вывод на сумму {amount} {valute} отклонено.',
        'select_withdraw_currency': 'Выберите валюту для вывода:',
        'withdraw_ton_button': 'TON',
        # 'withdraw_star_button': '⭐️ Stars', # Удалено по запросу пользователя
        'withdraw_eth_button': 'ETH',
        'balance_message': '💰 Ваш текущий баланс:\n\n'
        'TON: {balance_ton} USDT\n'
        'ETH: {balance_eth} USDT', # Строка Stars удалена по запросу пользователя
        'create_deal_step_1': 'Введите ID покупателя/продавца (ID человека, с которым вы хотите совершить сделку):',
        'deal_type_select': 'Выберите тип сделки:',
        'deal_type_buy': 'Купить',
        'deal_type_sell': 'Продать',
        'create_deal_step_2': 'Введите сумму сделки в USDT:',
        'create_deal_step_3': 'Выберите валюту:',
        'create_deal_ton_button': 'TON',
        # 'create_deal_star_button': '⭐️ Stars', # Удалено по запросу пользователя
        'create_deal_eth_button': 'ETH',
        'create_deal_step_4_sell': 'Введите описание товара, который вы продаете:',
        'create_deal_step_4_buy': 'Введите описание товара, который вы покупаете:',
        'deal_created_message': '✅ Сделка #{deal_id} успешно создана!\n\n'
        'Продавец: @{seller_username} (ID: {seller_id})\n'
        'Покупатель: @{buyer_username} (ID: {buyer_id})\n'
        'Сумма: {amount} {valute}\n'
        'Описание: {description}\n\n'
        'Ожидайте подтверждения от второго участника.',
        'deal_not_found': '🚫 Сделка #{deal_id} не найдена.',
        'deal_status_pending': '⏳ Ожидает подтверждения',
        'deal_status_confirmed': '✅ Подтверждена',
        'deal_status_seller_sent': '📦 Продавец отправил товар',
        'deal_status_completed': '💰 Завершена',
        'deal_status_rejected': '🚫 Отклонена',
        'deal_status_dispute': '🚨 Спор',
        'deal_details_message': '📜 Детали сделки #{deal_id}:\n\n'
        'Статус: {status}\n'
        'Продавец: @{seller_username} (ID: {seller_id})\n'
        'Покупатель: @{buyer_username} (ID: {buyer_id})\n'
        'Сумма: {amount} {valute}\n'
        'Описание: {description}\n\n'
        '{actions}',
        'deal_confirm_button': '✅ Подтвердить сделку',
        'deal_reject_button': '🚫 Отклонить сделку',
        'deal_seller_sent_button': '📦 Подтвердить отправку',
        'deal_buyer_received_button': '✅ Подтвердить получение',
        'deal_dispute_button': '🚨 Открыть спор',
        'deal_confirmed_message': '✅ Сделка #{deal_id} подтверждена обеими сторонами. Продавец, ожидается отправка товара.',
        'deal_rejected_message': '🚫 Сделка #{deal_id} отклонена.',
        'deal_seller_sent_message': '📦 Продавец подтвердил отправку товара по сделке #{deal_id}. Покупатель, ожидается подтверждение получения.',
        'deal_buyer_received_message': '✅ Покупатель подтвердил получение товара по сделке #{deal_id}. Сделка завершена, средства переведены Продавцу.',
        'deal_dispute_message': '🚨 По сделке #{deal_id} открыт спор. Администратор будет вызван для разрешения.',
        'only_deal_participant': '🚫 Вы не являетесь участником этой сделки.',
        'deal_already_confirmed': '🚫 Сделка уже подтверждена.',
        'deal_not_confirmed': '🚫 Сделка еще не подтверждена.',
        'not_seller': '🚫 Вы не являетесь Продавцом в этой сделке.',
        'not_buyer': '🚫 Вы не являетесь Покупателем в этой сделке.',
        'deal_already_sent': '🚫 Вы уже подтвердили отправку.',
        'deal_already_received': '🚫 Покупатель уже подтвердил получение.',
        'deal_already_completed': '🚫 Сделка уже завершена.',
        'deal_already_rejected': '🚫 Сделка уже отклонена.',
        'deal_already_dispute': '🚫 Спор по сделке уже открыт.',
        'admin_deal_dispute_notification': '🚨 Открыт спор по сделке #{deal_id} между @{seller_username} (Продавец) и @{buyer_username} (Покупатель). Сумма: {amount} {valute}.',
        'ref_link_message': '🤝 Ваша реферальная ссылка:\n\n<code>{ref_link}</code>\n\n'
        'Приглашайте друзей и получайте 5% от их комиссий по сделкам.',
        'admin_panel_button': '⚙️ Админ панель',
        'not_admin': '🚫 У вас нет прав Администратора.',
        'admin_menu_message': 'Добро пожаловать в Админ Панель:',
        'admin_add_admin_button': '➕ Добавить Администратора',
        'admin_remove_admin_button': '➖ Удалить Администратора',
        'admin_deposit_list_button': '💰 Пополнения (Ожидают)',
        'admin_withdraw_list_button': '📤 Выводы (Ожидают)',
        'admin_disputes_list_button': '🚨 Споры',
        'admin_set_balance_button': '💵 Установить Баланс',
        'admin_list_admins_button': '👥 Список Администраторов',
        'admin_add_admin_request': 'Enter user ID to grant administrator privileges:',
        'admin_remove_admin_request': 'Enter user ID to demote from administrators:',
        'admin_user_already_admin': '🚫 User ID {user_id} is already an administrator.',
        'admin_user_not_admin': '🚫 User ID {user_id} is not an administrator.',
        'admin_deposit_confirm_button': '✅ Confirm',
        'admin_deposit_reject_button': '🚫 Reject',
        'admin_withdraw_confirm_button': '✅ Confirm',
        'admin_withdraw_reject_button': '🚫 Reject',
        'unknown_command_message': '🚫 Unknown command',

        'admin_deposit_notification_message': 'Deposit request received from {username} ({user_id}) for {amount} {valute}.',
        'admin_withdraw_notification_message': 'Withdrawal request received from {username} ({user_id}) for {amount} {valute}.',
        'unknown_message_error': '🚫 Unknown message. Please select an action from the menu.',
        'error_message': '🚫 An error occurred. Please try again.'
    }
}


def get_text(lang, key, **kwargs):
    texts_to_use = MESSAGES.get(lang, MESSAGES['ru'])
    message_template = texts_to_use.get(key, '')

    if not message_template:
        fallback_lang = 'en' if lang == 'ru' else 'ru'
        message_template = MESSAGES.get(fallback_lang, {}).get(key, '')
        
    for k, v in kwargs.items():
        if k == 'valute' and v == 'ton':
            v = 'TON'
        elif k == 'valute' and v == 'eth':
            v = 'ETH'
        # elif k == 'valute' and v == 'star': # Удалено по запросу пользователя
        #     v = '⭐️ Stars'
            
        message_template = message_template.replace('{' + k + '}', str(v))
        
    return message_template