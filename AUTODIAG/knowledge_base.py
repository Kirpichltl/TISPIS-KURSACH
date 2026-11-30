# knowledge_base.py
# База знаний экспертной системы диагностики автомобиля.
# Все вопросы — в QUESTIONS, все правила — в RULES.

# ===================== КАТЕГОРИИ =====================
CATEGORIES = {
    "start": {
        "name": "Не заводится / запуск двигателя",
        "icon": "🔑",
        "description": "Двигатель не запускается, крутит стартером, глохнет",
        "symptoms": ["engine_cranks_slow", "lights_dim", "engine_no_crank",
                     "no_click", "lights_bright", "engine_cranks_ok", "no_start",
                     "clicking_sound", "engine_starts_then_dies", "cold_start_hard",
                     "hot_start_hard", "starter_grinding"],
    },
    "cooling": {
        "name": "Перегрев / охлаждение",
        "icon": "🌡",
        "description": "Температура выше нормы, утечка антифриза, вентилятор",
        "symptoms": ["temp_gauge_high", "coolant_loss", "fan_not_working",
                     "white_smoke", "coolant_smell", "heater_cold",
                     "coolant_bubbles", "coolant_discolored", "coolant_leak_under_car"],
    },
    "brakes": {
        "name": "Тормозная система",
        "icon": "🛑",
        "description": "Педаль, скрип, вибрация, ABS, ручник",
        "symptoms": ["brake_pedal_soft", "brake_fluid_loss", "brake_squeal",
                     "brake_pedal_vibration", "abs_light_on", "brake_pull",
                     "brake_grinding", "handbrake_weak", "abs_wrong_activation"],
    },
    "suspension": {
        "name": "Подвеска / рулевое",
        "icon": "🛞",
        "description": "Стуки, вибрации, увод в сторону, люфт руля, ГУР",
        "symptoms": ["steering_vibration", "vibration_at_speed", "steering_pull",
                     "uneven_tire_wear", "suspension_knock", "steering_play",
                     "bumpy_ride", "sagging_rear", "clunk_on_turns",
                     "steering_stiff", "steering_noise", "power_steering_leak"],
    },
    "transmission": {
        "name": "Коробка передач / сцепление",
        "icon": "⚙",
        "description": "Пробуксовка, рывки, хруст, задержки переключения",
        "symptoms": ["transmission_slip", "high_rpm_no_accel",
                     "gear_crunch", "clutch_pedal_soft", "transmission_shudder",
                     "delayed_engagement", "vibration_acceleration",
                     "cvt_judder", "gear_slip_reverse"],
    },
    "engine": {
        "name": "Двигатель / выхлоп",
        "icon": "🔧",
        "description": "Троит, дымит, расход масла/топлива, Check Engine",
        "symptoms": ["blue_smoke", "oil_consumption", "white_smoke",
                     "check_engine_light", "rough_idle", "knocking_engine",
                     "misfire_under_load", "loss_of_power", "idle_hunting",
                     "excessive_fuel", "turbo_lag"],
    },
    "electrics": {
        "name": "Электрика / заряд",
        "icon": "🔋",
        "description": "АКБ, генератор, индикаторы, утечка тока",
        "symptoms": ["battery_light_on", "dim_lights_while_running",
                     "battery_drain", "electrical_smell",
                     "dashboard_flickers", "headlights_dim",
                     "central_lock_fails", "sensor_errors"],
    },
}


# ===================== ВОПРОСЫ =====================
QUESTIONS = {
    # --- запуск ---
    "engine_cranks_slow": {"text": "Двигатель вращается стартером медленно (вяло)?",
                           "categories": ["start"], "applicable": {}},
    "lights_dim": {"text": "При попытке запуска яркость ламп на приборной панели заметно снижается?",
                   "categories": ["start"], "applicable": {}},
    "engine_no_crank": {"text": "При повороте ключа стартер вообще не вращается?",
                        "categories": ["start"], "applicable": {}},
    "no_click": {"text": "При повороте ключа не слышно щелчка втягивающего реле стартера?",
                 "categories": ["start"], "applicable": {}},
    "lights_bright": {"text": "Лампы на приборной панели горят ярко, без просадок?",
                      "categories": ["start"], "applicable": {}},
    "engine_cranks_ok": {"text": "Двигатель вращается стартером нормально, но не заводится?",
                         "categories": ["start"], "applicable": {}},
    "no_start": {"text": "Двигатель не запускается (нет вспышек в цилиндрах)?",
                 "categories": ["start"], "applicable": {}},
    "clicking_sound": {"text": "При запуске слышны частые щелчки (треск) из-под капота?",
                       "categories": ["start"], "applicable": {}},
    "engine_starts_then_dies": {"text": "Двигатель заводится и сразу глохнет?",
                                 "categories": ["start"], "applicable": {}},
    "cold_start_hard": {"text": "Плохо заводится на холодную (утром)?",
                        "categories": ["start"], "applicable": {}},
    "hot_start_hard": {"text": "Плохо заводится на горячую (после поездки)?",
                       "categories": ["start"], "applicable": {}},
    "starter_grinding": {"text": "При запуске слышен скрежет или металлический скрип?",
                         "categories": ["start"], "applicable": {}},

    # --- охлаждение ---
    "temp_gauge_high": {"text": "Температура двигателя по прибору выше нормы?",
                        "categories": ["cooling"], "applicable": {}},
    "coolant_loss": {"text": "Замечаете утечку охлаждающей жидкости или приходится часто доливать антифриз?",
                     "categories": ["cooling", "engine"], "applicable": {}},
    "fan_not_working": {"text": "Вентилятор охлаждения не включается при нагреве двигателя?",
                        "categories": ["cooling"], "applicable": {}},
    "coolant_smell": {"text": "Чувствуется сладковатый запах антифриза под капотом или в салоне?",
                      "categories": ["cooling"], "applicable": {}},
    "heater_cold": {"text": "Печка дует холодным воздухом при прогретом двигателе?",
                    "categories": ["cooling"], "applicable": {}},
    "coolant_bubbles": {"text": "В расширительном бачке идут пузыри при работающем двигателе?",
                        "categories": ["cooling"], "applicable": {}},
    "coolant_discolored": {"text": "Антифриз потерял цвет или стал мутным?",
                           "categories": ["cooling"], "applicable": {}},
    "coolant_leak_under_car": {"text": "Под машиной остаются лужи охлаждающей жидкости?",
                               "categories": ["cooling"], "applicable": {}},

    # --- тормоза ---
    "brake_pedal_soft": {"text": "Педаль тормоза стала мягкой / проваливается?",
                         "categories": ["brakes"], "applicable": {}},
    "brake_fluid_loss": {"text": "Уровень тормозной жидкости в бачке понижается?",
                         "categories": ["brakes"], "applicable": {}},
    "brake_squeal": {"text": "При торможении слышен скрип или визг?",
                     "categories": ["brakes"], "applicable": {}},
    "brake_pedal_vibration": {"text": "При торможении чувствуется вибрация на педали?",
                              "categories": ["brakes"], "applicable": {}},
    "abs_light_on": {"text": "Горит индикатор ABS на приборной панели?",
                     "categories": ["brakes"], "applicable": {}},
    "brake_pull": {"text": "При торможении автомобиль уводит в сторону?",
                   "categories": ["brakes"], "applicable": {}},
    "brake_grinding": {"text": "При торможении слышен металлический скрежет?",
                       "categories": ["brakes"], "applicable": {}},
    "handbrake_weak": {"text": "Ручник плохо держит на уклоне?",
                       "categories": ["brakes"], "applicable": {}},
    "abs_wrong_activation": {"text": "ABS срабатывает на сухом покрытии при лёгком торможении?",
                             "categories": ["brakes"], "applicable": {}},

    # --- подвеска ---
    "steering_vibration": {"text": "Ощущается вибрация на руле?",
                           "categories": ["suspension"], "applicable": {}},
    "vibration_at_speed": {"text": "Вибрация усиливается на скорости 80–120 км/ч?",
                           "categories": ["suspension"], "applicable": {}},
    "steering_pull": {"text": "Автомобиль уводит в сторону при движении по прямой?",
                      "categories": ["suspension"], "applicable": {}},
    "uneven_tire_wear": {"text": "Наблюдается неравномерный износ шин?",
                         "categories": ["suspension"], "applicable": {}},
    "suspension_knock": {"text": "Слышны стуки в подвеске при проезде неровностей?",
                         "categories": ["suspension"], "applicable": {}},
    "steering_play": {"text": "Увеличенный люфт рулевого колеса?",
                      "categories": ["suspension"], "applicable": {}},
    "bumpy_ride": {"text": "Машина стала жёсткой, все неровности чувствуются острее?",
                   "categories": ["suspension"], "applicable": {}},
    "sagging_rear": {"text": "Просела задняя часть автомобиля?",
                     "categories": ["suspension"], "applicable": {}},
    "clunk_on_turns": {"text": "Стук при поворотах (особенно на скорости)?",
                       "categories": ["suspension"], "applicable": {}},
    "steering_stiff": {"text": "Руль стал тугим, тяжело поворачивать?",
                       "categories": ["suspension"], "applicable": {}},
    "steering_noise": {"text": "При повороте руля слышен вой или гул?",
                       "categories": ["suspension"], "applicable": {}},
    "power_steering_leak": {"text": "Уровень жидкости ГУР понижается?",
                            "categories": ["suspension"], "applicable": {}},

    # --- трансмиссия ---
    "transmission_slip": {"text": "АКПП «пробуксовывает» (обороты растут, скорость не увеличивается)?",
                          "categories": ["transmission"],
                          "applicable": {"transmission": ["AT", "CVT", "DCT"]}},
    "high_rpm_no_accel": {"text": "При нажатии на газ обороты растут, но ускорения нет?",
                          "categories": ["transmission"],
                          "applicable": {"transmission": ["AT", "CVT", "DCT"]}},
    "transmission_shudder": {"text": "При переключении передач ощущаются толчки/рывки?",
                             "categories": ["transmission"],
                             "applicable": {"transmission": ["AT", "CVT", "DCT"]}},
    "gear_crunch": {"text": "При включении передач (особенно задней) слышен хруст?",
                    "categories": ["transmission"], "applicable": {"transmission": ["MT"]}},
    "clutch_pedal_soft": {"text": "Педаль сцепления стала мягкой или «провалилась»?",
                          "categories": ["transmission"], "applicable": {"transmission": ["MT"]}},
    "delayed_engagement": {"text": "При включении D или R есть пауза перед началом движения?",
                           "categories": ["transmission"],
                           "applicable": {"transmission": ["AT", "CVT", "DCT"]}},
    "vibration_acceleration": {"text": "При разгоне чувствуется вибрация?",
                               "categories": ["transmission", "suspension"], "applicable": {}},
    "cvt_judder": {"text": "При разгоне ощущаются рывки/подёргивания (вариатор)?",
                   "categories": ["transmission"], "applicable": {"transmission": ["CVT"]}},
    "gear_slip_reverse": {"text": "Задняя передача пробуксовывает или не включается?",
                          "categories": ["transmission"],
                          "applicable": {"transmission": ["AT", "CVT"]}},

    # --- двигатель ---
    "blue_smoke": {"text": "Из выхлопной трубы идёт сизый (синий) дым?",
                   "categories": ["engine"], "applicable": {}},
    "oil_consumption": {"text": "Расход моторного масла заметно увеличился?",
                        "categories": ["engine"], "applicable": {}},
    "white_smoke": {"text": "Из выхлопной трубы идёт густой белый дым?",
                    "categories": ["engine", "cooling"], "applicable": {}},
    "check_engine_light": {"text": "Горит индикатор «Check Engine»?",
                           "categories": ["engine"], "applicable": {}},
    "rough_idle": {"text": "Двигатель работает неровно на холостых (троит)?",
                   "categories": ["engine"], "applicable": {}},
    "knocking_engine": {"text": "Слышны стуки/детонация под нагрузкой?",
                        "categories": ["engine"], "applicable": {"fuel_type": ["petrol", "hybrid"]}},
    "misfire_under_load": {"text": "Под нагрузкой двигатель троит, дёргается?",
                           "categories": ["engine"], "applicable": {}},
    "loss_of_power": {"text": "Заметно упала мощность двигателя?",
                      "categories": ["engine"], "applicable": {}},
    "idle_hunting": {"text": "Плавают обороты на холостом ходу?",
                     "categories": ["engine"], "applicable": {}},
    "excessive_fuel": {"text": "Расход топлива заметно вырос?",
                       "categories": ["engine"], "applicable": {}},
    "turbo_lag": {"text": "Турбина не даёт тягу, машина «тупит» при разгоне?",
                  "categories": ["engine"], "applicable": {"fuel_type": ["petrol", "diesel"]}},

    # --- электрика ---
    "battery_light_on": {"text": "Горит индикатор заряда аккумулятора на приборной панели?",
                         "categories": ["electrics"], "applicable": {}},
    "dim_lights_while_running": {"text": "Свет фар тускнеет при работающем двигателе на холостых?",
                                 "categories": ["electrics"], "applicable": {}},
    "battery_drain": {"text": "Аккумулятор разряжается, если машина стоит несколько дней?",
                      "categories": ["electrics"], "applicable": {}},
    "electrical_smell": {"text": "Чувствуется запах горелой проводки или плавленой пластмассы?",
                         "categories": ["electrics"], "applicable": {}},
    "dashboard_flickers": {"text": "Приборная панель мигает или работает с перебоями?",
                           "categories": ["electrics"], "applicable": {}},
    "headlights_dim": {"text": "Фары светят тускло даже на оборотах?",
                       "categories": ["electrics"], "applicable": {}},
    "central_lock_fails": {"text": "Центральный замок срабатывает не с первого раза?",
                           "categories": ["electrics"], "applicable": {}},
    "sensor_errors": {"text": "На приборке горят несколько индикаторов (гирлянда)?",
                      "categories": ["electrics"], "applicable": {}},
}


# ===================== ПРАВИЛА =====================
RULES = [
    # ---------- ПУСК ----------
    {"id": "R01", "symptoms": ["engine_cranks_slow", "lights_dim"],
     "diagnosis": "Разряженный или неисправный аккумулятор",
     "recommendation": "Проверьте напряжение на клеммах АКБ (≥12.6 В при заглушенном двигателе). "
                       "При необходимости зарядите или замените. Зачистите и протяните клеммы.",
     "weight": 10.0, "applicable": {}},
    {"id": "R02", "symptoms": ["engine_no_crank", "lights_dim", "no_click"],
     "diagnosis": "Проблема с цепью стартера или втягивающим реле",
     "recommendation": "Проверьте предохранитель стартера, клеммы, массовые провода. "
                       "Если щелчка нет — вероятно, втягивающее реле или замок зажигания.",
     "weight": 9.0, "applicable": {}},
    {"id": "R03", "symptoms": ["engine_no_crank", "lights_bright", "no_click"],
     "diagnosis": "Неисправность стартера или блокировка запуска",
     "recommendation": "АКБ в норме, но стартер не реагирует. Проверьте реле, иммобилайзер "
                       "(попробуйте второй ключ), проводку от замка зажигания к стартеру.",
     "weight": 8.5, "applicable": {}},
    {"id": "R04", "symptoms": ["engine_cranks_ok", "no_start"],
     "diagnosis": "Проблема с подачей топлива или искрой",
     "recommendation": "Проверьте наличие топлива, давление в рампе, работу бензонасоса. "
                       "Снимите свечу, приложите к массе и покрутите стартером — есть ли искра.",
     "weight": 9.0, "applicable": {"fuel_type": ["petrol", "hybrid"]}},
    {"id": "R04d", "symptoms": ["engine_cranks_ok", "no_start", "clicking_sound"],
     "diagnosis": "Неисправность свечей накаливания (дизель)",
     "recommendation": "Холодный дизель плохо запускается и «трещит» — вероятен отказ свечей "
                       "накаливания или блока управления. Проверьте свечи и реле накала.",
     "weight": 9.0, "applicable": {"fuel_type": ["diesel"]}},
    {"id": "R21", "symptoms": ["engine_starts_then_dies"],
     "diagnosis": "Возможная проблема с датчиком/подачей топлива",
     "recommendation": "Заводится и глохнет — проверьте датчик коленвала, давление топлива, "
                       "сигнализацию/иммобилайзер. Часто виноват датчик коленвала.",
     "weight": 5.5, "applicable": {}},
    {"id": "R22", "symptoms": ["cold_start_hard"],
     "diagnosis": "Проблемы холодного пуска (свечи/форсунки/АКБ)",
     "recommendation": "Проверьте свечи, компрессию, АКБ, датчик температуры ОЖ. На дизеле — свечи накала.",
     "weight": 5.0, "applicable": {}, "wear_related": True,
     "related_parts": ["свеч", "аккумулятор"]},
    {"id": "R23", "symptoms": ["hot_start_hard"],
     "diagnosis": "Проблемы горячего пуска (форсунки, давление топлива)",
     "recommendation": "Проверьте форсунки и регулятор давления топлива — на горячую возможны утечки.",
     "weight": 4.5, "applicable": {}},
    {"id": "R24", "symptoms": ["starter_grinding"],
     "diagnosis": "Износ бендикса стартера или венца маховика",
     "recommendation": "Скрежет при запуске — вероятен износ бендикса или зубьев маховика. "
                       "Требуется снятие стартера.",
     "weight": 6.0, "applicable": {}, "wear_related": True, "related_parts": ["стартер"]},

    # ---------- ОХЛАЖДЕНИЕ ----------
    {"id": "R06", "symptoms": ["temp_gauge_high", "coolant_loss"],
     "diagnosis": "Утечка охлаждающей жидкости / перегрев",
     "recommendation": "Проверьте уровень антифриза, патрубки, радиатор и бачок. "
                       "НЕ открывайте крышку радиатора на горячем двигателе!",
     "weight": 10.0, "applicable": {}},
    {"id": "R07", "symptoms": ["temp_gauge_high", "fan_not_working"],
     "diagnosis": "Неисправность вентилятора охлаждения или датчика температуры",
     "recommendation": "Проверьте предохранитель, реле и разъём вентилятора. "
                       "Если вентилятор исправен — возможен отказ датчика температуры ОЖ.",
     "weight": 9.0, "applicable": {}},
    {"id": "R06b", "symptoms": ["white_smoke", "coolant_loss"],
     "diagnosis": "Пробита прокладка ГБЦ или трещина в головке блока",
     "recommendation": "Белый густой дым с запахом антифриза + утечка без подтёков — "
                       "типичные признаки попадания антифриза в цилиндры. Требуется серьёзный ремонт.",
     "weight": 10.0, "applicable": {}},
    {"id": "R06c", "symptoms": ["heater_cold", "temp_gauge_high"],
     "diagnosis": "Заклинивший термостат или воздушная пробка в системе",
     "recommendation": "Проверьте термостат (патрубок радиатора должен нагреваться после прогрева), "
                       "удалите воздушную пробку. Частая причина — завоздушивание после замены ОЖ.",
     "weight": 8.5, "applicable": {}},
    {"id": "R25", "symptoms": ["coolant_bubbles", "temp_gauge_high"],
     "diagnosis": "Пробита прокладка ГБЦ (газы в системе охлаждения)",
     "recommendation": "Пузыри в бачке — типичный признак прорыва газов. Не эксплуатируйте авто. "
                       "Требуется опрессовка и замена прокладки ГБЦ.",
     "weight": 9.0, "applicable": {}},
    {"id": "R26", "symptoms": ["coolant_bubbles"],
     "diagnosis": "Воздушная пробка в системе охлаждения",
     "recommendation": "Попробуйте удалить воздушную пробку (прогреть с открытой крышкой). "
                       "Если пузыри продолжаются — возможна прокладка ГБЦ.",
     "weight": 4.0, "applicable": {}},
    {"id": "R27", "symptoms": ["coolant_discolored"],
     "diagnosis": "Старый антифриз / загрязнение системы",
     "recommendation": "Замените антифриз с промывкой системы. Мутный цвет — признак коррозии "
                       "или смешивания разных типов.",
     "weight": 3.5, "applicable": {}},
    {"id": "R28", "symptoms": ["coolant_leak_under_car"],
     "diagnosis": "Утечка охлаждающей жидкости (патрубки, радиатор, помпа)",
     "recommendation": "Проверьте патрубки, радиатор, водяную помпу, расширительный бачок. "
                       "Опрессуйте систему для точного поиска.",
     "weight": 6.0, "applicable": {}},

    # ---------- ТОРМОЗА ----------
    {"id": "R08", "symptoms": ["brake_pedal_soft", "brake_fluid_loss"],
     "diagnosis": "Утечка тормозной жидкости / воздух в системе",
     "recommendation": "НЕМЕДЛЕННО проверьте уровень жидкости, шланги и трубки. "
                       "Не эксплуатируйте автомобиль до устранения утечки. Требуется прокачка.",
     "weight": 10.0, "applicable": {}},
    {"id": "R09", "symptoms": ["brake_squeal", "brake_pedal_vibration"],
     "diagnosis": "Износ тормозных колодок или деформация дисков",
     "recommendation": "Проверьте толщину колодок (мин. 2–3 мм). При вибрации педали "
                       "вероятно коробление дисков — требуется замена или проточка.",
     "weight": 8.5, "applicable": {}, "wear_related": True,
     "related_parts": ["колодк", "диск"]},
    {"id": "R09b", "symptoms": ["brake_squeal"],
     "diagnosis": "Износ тормозных колодок (скрип-индикатор)",
     "recommendation": "Скрип при торможении часто вызван индикатором износа. "
                       "Проверьте толщину колодок на всех колёсах.",
     "weight": 6.5, "applicable": {}, "wear_related": True, "related_parts": ["колодк"]},
    {"id": "R18", "symptoms": ["abs_light_on", "brake_pedal_soft"],
     "diagnosis": "Неисправность ABS или датчика колеса",
     "recommendation": "Считайте коды ошибок сканером. Часто виноват датчик ABS на колесе "
                       "(загрязнение/обрыв). Проверьте также блок ABS.",
     "weight": 8.0, "applicable": {}},
    {"id": "R29", "symptoms": ["brake_grinding"],
     "diagnosis": "Износ тормозных колодок до металла",
     "recommendation": "СРОЧНО проверьте колодки — скрежет означает, что фрикционный слой стёрт. "
                       "Возможен износ дисков. Не откладывайте ремонт!",
     "weight": 8.0, "applicable": {}, "wear_related": True, "related_parts": ["колодк"]},
    {"id": "R30", "symptoms": ["handbrake_weak"],
     "diagnosis": "Растяжение троса ручника или износ задних колодок",
     "recommendation": "Отрегулируйте трос ручника. На дисковых тормозах — проверьте задние "
                       "колодки и механизм стояночного тормоза.",
     "weight": 4.0, "applicable": {}},
    {"id": "R31", "symptoms": ["abs_wrong_activation"],
     "diagnosis": "Неисправность датчика ABS или грязный ротор",
     "recommendation": "Проверьте датчики ABS на колёсах, очистите роторы (гребёнки). "
                       "Считайте ошибки сканером.",
     "weight": 5.5, "applicable": {}},

    # ---------- ПОДВЕСКА ----------
    {"id": "R10", "symptoms": ["steering_vibration", "vibration_at_speed"],
     "diagnosis": "Дисбаланс колёс или износ элементов подвески",
     "recommendation": "Проверьте балансировку, давление в шинах, люфт шаровых опор и рулевых тяг. "
                       "Вибрация 80–120 км/ч обычно связана с балансировкой.",
     "weight": 7.5, "applicable": {}},
    {"id": "R11", "symptoms": ["steering_pull", "uneven_tire_wear"],
     "diagnosis": "Нарушение углов установки колёс (развал-схождение)",
     "recommendation": "Выполните регулировку развала-схождения. Также проверьте давление "
                       "в шинах и износ сайлентблоков/шаровых.",
     "weight": 7.5, "applicable": {}},
    {"id": "R10b", "symptoms": ["suspension_knock", "steering_play"],
     "diagnosis": "Износ шаровых опор, рулевых тяг или сайлентблоков",
     "recommendation": "Проверьте люфт шаровых, рулевых наконечников и тяг. "
                       "Изношенные сайлентблоки рычагов дают стук на неровностях.",
     "weight": 8.5, "applicable": {}, "wear_related": True,
     "related_parts": ["шаров", "рычаг", "сайлентблок", "тяг"]},
    {"id": "R32", "symptoms": ["bumpy_ride", "suspension_knock"],
     "diagnosis": "Износ амортизаторов",
     "recommendation": "Проверьте амортизаторы на подтёки и раскачивание кузова. Изношенные "
                       "амортизаторы ухудшают управляемость и увеличивают тормозной путь.",
     "weight": 6.5, "applicable": {}, "wear_related": True, "related_parts": ["амортизатор"]},
    {"id": "R33", "symptoms": ["sagging_rear"],
     "diagnosis": "Просевшие пружины или износ задних амортизаторов",
     "recommendation": "Проверьте задние пружины (могут лопнуть витки) и амортизаторы. "
                       "На пневмоподвеске — утечки.",
     "weight": 5.0, "applicable": {}},
    {"id": "R34", "symptoms": ["clunk_on_turns"],
     "diagnosis": "Износ ШРУСа или ступичного подшипника",
     "recommendation": "Хруст/стук при поворотах — типичный признак износа наружного ШРУСа. "
                       "Проверьте пыльники и люфт приводов.",
     "weight": 6.0, "applicable": {}, "wear_related": True,
     "related_parts": ["шрус", "пыльник"]},
    {"id": "R35", "symptoms": ["steering_stiff"],
     "diagnosis": "Неисправность ГУР/ЭУР",
     "recommendation": "Проверьте уровень жидкости ГУР (если есть), ремень привода насоса ГУР. "
                       "На ЭУР — считайте ошибки.",
     "weight": 5.5, "applicable": {}},
    {"id": "R48", "symptoms": ["steering_noise", "power_steering_leak"],
     "diagnosis": "Неисправность насоса ГУР / износ рейки",
     "recommendation": "Вой при повороте + утечка — износ насоса ГУР. Проверьте рейку на люфт "
                       "и подтёки.",
     "weight": 7.0, "applicable": {}, "wear_related": True,
     "related_parts": ["гур", "рейк"]},
    {"id": "R49", "symptoms": ["steering_noise"],
     "diagnosis": "Износ насоса ГУР или подшипника рулевой колонки",
     "recommendation": "Проверьте уровень жидкости ГУР. Если насос — характерный вой при повороте.",
     "weight": 4.0, "applicable": {}},

    # ---------- ТРАНСМИССИЯ ----------
    {"id": "R12", "symptoms": ["transmission_slip", "high_rpm_no_accel"],
     "diagnosis": "Износ фрикционов АКПП или низкий уровень масла",
     "recommendation": "Проверьте уровень и состояние ATF. Тёмная жидкость с запахом гари "
                       "говорит об износе фрикционов. Требуется диагностика АКПП.",
     "weight": 9.0, "applicable": {"transmission": ["AT", "CVT", "DCT"]},
     "wear_related": True, "related_parts": ["акпп", "фрикцион"]},
    {"id": "R12b", "symptoms": ["transmission_shudder"],
     "diagnosis": "Проблемы с гидроблоком / соленоидами АКПП",
     "recommendation": "Толчки при переключении — типичный симптом износа соленоидов "
                       "или загрязнения гидроблока. Требуется компьютерная диагностика АКПП.",
     "weight": 7.5, "applicable": {"transmission": ["AT", "CVT", "DCT"]}},
    {"id": "R13", "symptoms": ["gear_crunch", "clutch_pedal_soft"],
     "diagnosis": "Неисправность сцепления (МКПП)",
     "recommendation": "Проверьте уровень жидкости в бачке сцепления, состояние рабочего "
                       "и главного цилиндров. Хруст часто указывает на износ выжимного "
                       "подшипника или корзины.",
     "weight": 8.5, "applicable": {"transmission": ["MT"]},
     "wear_related": True, "related_parts": ["сцеплен", "корзин", "выжимн"]},
    {"id": "R36", "symptoms": ["delayed_engagement"],
     "diagnosis": "Износ фрикционов/масляного насоса АКПП",
     "recommendation": "Задержка при включении D/R — ранний признак износа АКПП. "
                       "Проверьте уровень и состояние ATF, продиагностируйте коробку.",
     "weight": 7.0, "applicable": {"transmission": ["AT", "CVT", "DCT"]},
     "wear_related": True, "related_parts": ["акпп"]},
    {"id": "R37", "symptoms": ["vibration_acceleration"],
     "diagnosis": "Износ ШРУСов или внутренних гранат",
     "recommendation": "Вибрация при разгоне — вероятен износ внутренних ШРУСов. "
                       "Проверьте также опоры двигателя.",
     "weight": 5.5, "applicable": {}, "wear_related": True,
     "related_parts": ["шрус", "гранат"]},
    {"id": "R38", "symptoms": ["cvt_judder"],
     "diagnosis": "Загрязнение/износ ремня или шкивов вариатора",
     "recommendation": "Рывки вариатора — критический симптом. Требуется замена масла CVT "
                       "и диагностика. Не эксплуатируйте в агрессивном режиме.",
     "weight": 7.5, "applicable": {"transmission": ["CVT"]}, "wear_related": True},
    {"id": "R39", "symptoms": ["gear_slip_reverse"],
     "diagnosis": "Серьёзный износ АКПП",
     "recommendation": "Пробуксовка задней передачи — критично! Требуется капитальный ремонт "
                       "или замена АКПП. Не откладывайте.",
     "weight": 9.0, "applicable": {"transmission": ["AT", "CVT"]}},

    # ---------- ДВИГАТЕЛЬ ----------
    {"id": "R14", "symptoms": ["blue_smoke", "oil_consumption"],
     "diagnosis": "Повышенный расход масла / износ поршневой группы",
     "recommendation": "Синий дым = сгорание масла. Проверьте маслосъёмные колпачки и "
                       "поршневые кольца. Требуется замер компрессии.",
     "weight": 9.0, "applicable": {}, "wear_related": True,
     "related_parts": ["кольц", "маслосъёмн", "колпачк"]},
    {"id": "R16", "symptoms": ["check_engine_light", "rough_idle"],
     "diagnosis": "Пропуски зажигания / неисправность датчиков",
     "recommendation": "Считайте коды ошибок OBD-II. Частые причины: свечи, катушки, "
                       "датчик кислорода, загрязнение дросселя.",
     "weight": 8.0, "applicable": {"fuel_type": ["petrol", "hybrid"]},
     "wear_related": True, "related_parts": ["свеч", "катушк", "дроссел"]},
    {"id": "R16d", "symptoms": ["check_engine_light", "rough_idle"],
     "diagnosis": "Неисправность форсунок / EGR (дизель)",
     "recommendation": "Считайте ошибки. Частые причины: засорение форсунок, клапан EGR, "
                       "датчик давления в рампе.",
     "weight": 8.0, "applicable": {"fuel_type": ["diesel"]},
     "wear_related": True, "related_parts": ["форсунк", "egr"]},
    {"id": "R17", "symptoms": ["knocking_engine", "check_engine_light"],
     "diagnosis": "Детонация / неверный угол зажигания",
     "recommendation": "Проверьте качество топлива, датчик детонации, свечи. "
                       "Возможно, требуется диагностика системы зажигания.",
     "weight": 7.5, "applicable": {"fuel_type": ["petrol", "hybrid"]}},
    {"id": "R40", "symptoms": ["misfire_under_load", "check_engine_light"],
     "diagnosis": "Пропуски зажигания под нагрузкой (катушки/свечи)",
     "recommendation": "Считайте ошибки. Наиболее частые: катушка, свечи, форсунка. "
                       "Проверьте ВВ-провода.",
     "weight": 7.0, "applicable": {"fuel_type": ["petrol", "hybrid"]},
     "wear_related": True, "related_parts": ["катушк", "свеч", "провод"]},
    {"id": "R41", "symptoms": ["loss_of_power"],
     "diagnosis": "Забитый катализатор, ДМРВ или воздушный фильтр",
     "recommendation": "Проверьте воздушный фильтр, расходомер (ДМРВ), противодавление "
                       "катализатора. Часто виноват ДМРВ.",
     "weight": 4.5, "applicable": {}, "wear_related": True,
     "related_parts": ["катализатор", "дмрв", "воздушный фильтр"]},
    {"id": "R42", "symptoms": ["idle_hunting"],
     "diagnosis": "Загрязнение дроссельной заслонки / клапан ХХ",
     "recommendation": "Промойте дроссельный узел и клапан холостого хода. "
                       "Проверьте на подсос воздуха.",
     "weight": 5.5, "applicable": {}},
    {"id": "R43", "symptoms": ["excessive_fuel"],
     "diagnosis": "Богатая смесь / неисправность ДМРВ или лямбды",
     "recommendation": "Считайте топливные коррекции сканером. Часто виноват ДМРВ "
                       "или датчик кислорода.",
     "weight": 5.0, "applicable": {}},
    {"id": "R44", "symptoms": ["turbo_lag"],
     "diagnosis": "Износ турбины или утечка во впуске/интеркулере",
     "recommendation": "Проверьте люфт крыльчатки, работу вестгейта, целостность патрубков. "
                       "Дизель — проверьте геометрию (VNT).",
     "weight": 6.5, "applicable": {"fuel_type": ["petrol", "diesel"]},
     "wear_related": True, "related_parts": ["турбин"]},

    # ---------- ЭЛЕКТРИКА ----------
    {"id": "R05", "symptoms": ["battery_light_on", "dim_lights_while_running"],
     "diagnosis": "Неисправность генератора или ремня привода",
     "recommendation": "Проверьте натяжение ремня. Измерьте напряжение на клеммах АКБ "
                       "при работающем двигателе (должно быть 13.5–14.5 В). "
                       "Если ниже — генератор или регулятор напряжения.",
     "weight": 10.0, "applicable": {}},
    {"id": "R19", "symptoms": ["battery_drain"],
     "diagnosis": "Паразитная утечка тока",
     "recommendation": "Измерьте ток утечки мультиметром (норма <50 мА). "
                       "Отключайте предохранители по одному, чтобы найти цепь. "
                       "Часто виноваты магнитола, сигнализация, свет в багажнике.",
     "weight": 7.0, "applicable": {}},
    {"id": "R20", "symptoms": ["electrical_smell"],
     "diagnosis": "Короткое замыкание / оплавление проводки",
     "recommendation": "НЕМЕДЛЕННО прекратите эксплуатацию. Проверьте предохранители, "
                       "жгуты проводки, разъёмы. Возможна причина — нештатное оборудование.",
     "weight": 10.0, "applicable": {}},
    {"id": "R45", "symptoms": ["dashboard_flickers"],
     "diagnosis": "Проблемы с массой или генератором",
     "recommendation": "Проверьте клеммы АКБ, массовые провода, состояние генератора. "
                       "Мигание приборки — классический признак плохой массы.",
     "weight": 4.5, "applicable": {}},
    {"id": "R46", "symptoms": ["headlights_dim", "dim_lights_while_running"],
     "diagnosis": "Износ генератора / реле-регулятора",
     "recommendation": "Измерьте напряжение на АКБ при работающем двигателе (13.5–14.5 В). "
                       "Ниже — генератор или реле-регулятор.",
     "weight": 6.5, "applicable": {}},
    {"id": "R47", "symptoms": ["sensor_errors"],
     "diagnosis": "Проблемы с электрикой / просадка напряжения",
     "recommendation": "Проверьте напряжение АКБ и генератора, состояние масс. "
                       "Гирлянда на приборке часто вызвана просадкой напряжения.",
     "weight": 4.0, "applicable": {}},

    # ---------- УНИВЕРСАЛЬНЫЕ «СЛАБЫЕ» ПРАВИЛА ----------
    {"id": "R50", "symptoms": ["check_engine_light"],
     "diagnosis": "Есть ошибка в ЭБУ — требуется диагностика",
     "recommendation": "Горит Check Engine — обязательно считайте коды ошибок сканером OBD-II. "
                       "Без этого точный диагноз невозможен.",
     "weight": 3.5, "applicable": {}},
    {"id": "R51", "symptoms": ["oil_consumption"],
     "diagnosis": "Повышенный расход масла",
     "recommendation": "Проверьте уровень (может быть износ колец, колпачков, турбины "
                       "или течь). Следите за уровнем, чтобы не допустить масляного голодания.",
     "weight": 3.5, "applicable": {}, "wear_related": True},
    {"id": "R52", "symptoms": ["vibration_at_speed"],
     "diagnosis": "Дисбаланс колёс (универсальная причина)",
     "recommendation": "Проверьте балансировку всех колёс, особенно передних. "
                       "Вибрация 80–120 км/ч — классический признак.",
     "weight": 3.5, "applicable": {}},
]