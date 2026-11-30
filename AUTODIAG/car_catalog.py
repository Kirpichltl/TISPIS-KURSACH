# car_catalog.py
# Каталог: шаблон всех деталей + конфигурации автомобилей + список двигателей для свапа.

# ===================== ШАБЛОН ВСЕХ ДЕТАЛЕЙ =====================
# Каждая деталь имеет: name, interval_km (или None), applicable (по полям авто — необязательно).
# В конкретном авто через parts_overrides задаются OEM и спецификации.
PARTS_TEMPLATE = {
    "Двигатель": [
        {"name": "Ремень ГРМ", "interval_km": 60000},
        {"name": "Натяжитель ремня ГРМ", "interval_km": 60000},
        {"name": "Ролик ремня ГРМ", "interval_km": 60000},
        {"name": "Цепь ГРМ", "interval_km": 200000},
        {"name": "Свечи зажигания", "interval_km": 30000, "applicable": {"fuel_type": ["petrol", "hybrid"]}},
        {"name": "Катушки зажигания", "interval_km": None, "applicable": {"fuel_type": ["petrol", "hybrid"]}},
        {"name": "Свечи накаливания", "interval_km": None, "applicable": {"fuel_type": ["diesel"]}},
        {"name": "Форсунки", "interval_km": None},
        {"name": "Топливный насос", "interval_km": None},
        {"name": "Прокладка клапанной крышки", "interval_km": None},
        {"name": "Прокладка ГБЦ", "interval_km": None},
        {"name": "Сальник коленвала передний", "interval_km": None},
        {"name": "Сальник коленвала задний", "interval_km": None},
        {"name": "Масляный фильтр", "interval_km": 10000},
        {"name": "Воздушный фильтр", "interval_km": 30000},
        {"name": "Топливный фильтр", "interval_km": 30000},
        {"name": "Салонный фильтр", "interval_km": 30000},
        {"name": "Моторное масло", "interval_km": 10000},
        {"name": "Ремень навесного оборудования", "interval_km": 60000},
    ],
    "Тормозная система": [
        {"name": "Передние тормозные колодки", "interval_km": 30000},
        {"name": "Задние тормозные колодки", "interval_km": 40000},
        {"name": "Передние тормозные диски", "interval_km": 60000},
        {"name": "Задние тормозные диски", "interval_km": 80000},
        {"name": "Передние суппорты", "interval_km": None},
        {"name": "Задние суппорты", "interval_km": None},
        {"name": "Главный тормозной цилиндр", "interval_km": None},
        {"name": "Тормозные шланги", "interval_km": None},
        {"name": "Тормозная жидкость", "interval_km": 60000},
        {"name": "Датчик ABS передний", "interval_km": None},
        {"name": "Датчик ABS задний", "interval_km": None},
    ],
    "Подвеска": [
        {"name": "Передние амортизаторы", "interval_km": 100000},
        {"name": "Задние амортизаторы", "interval_km": 100000},
        {"name": "Передние пружины", "interval_km": None},
        {"name": "Задние пружины", "interval_km": None},
        {"name": "Передние опоры амортизаторов", "interval_km": None},
        {"name": "Шаровые опоры", "interval_km": 100000},
        {"name": "Передние рычаги", "interval_km": 120000},
        {"name": "Сайлентблоки передних рычагов", "interval_km": 100000},
        {"name": "Сайлентблоки задней балки", "interval_km": 120000},
        {"name": "Стойки стабилизатора", "interval_km": 60000},
        {"name": "Втулки стабилизатора", "interval_km": 60000},
        {"name": "Рулевые тяги", "interval_km": 100000},
        {"name": "Рулевые наконечники", "interval_km": 80000},
        {"name": "Пыльники рулевых тяг", "interval_km": None},
        {"name": "Передние ступичные подшипники", "interval_km": None},
        {"name": "Задние ступичные подшипники", "interval_km": None},
        {"name": "Опоры двигателя", "interval_km": None},
        {"name": "Опоры КПП", "interval_km": None},
        {"name": "Рулевая рейка", "interval_km": None},
    ],
    "Трансмиссия": [
        {"name": "Сцепление", "interval_km": 150000, "applicable": {"transmission": ["MT"]}},
        {"name": "Выжимной подшипник", "interval_km": 150000, "applicable": {"transmission": ["MT"]}},
        {"name": "Рабочий цилиндр сцепления", "interval_km": None, "applicable": {"transmission": ["MT"]}},
        {"name": "Масло МКПП", "interval_km": 100000, "applicable": {"transmission": ["MT"]}},
        {"name": "ATF (масло АКПП)", "interval_km": 80000, "applicable": {"transmission": ["AT", "CVT", "DCT"]}},
        {"name": "Фильтр АКПП", "interval_km": 80000, "applicable": {"transmission": ["AT", "CVT", "DCT"]}},
        {"name": "Наружные ШРУСы", "interval_km": None},
        {"name": "Внутренние ШРУСы", "interval_km": None},
        {"name": "Пыльники ШРУСов", "interval_km": None},
        {"name": "Дифференциал (масло)", "interval_km": None},
    ],
    "Электрика": [
        {"name": "Аккумулятор", "interval_km": 60000},
        {"name": "Стартер", "interval_km": None},
        {"name": "Генератор", "interval_km": None},
        {"name": "Ремень генератора", "interval_km": 60000},
    ],
    "Охлаждение": [
        {"name": "Термостат", "interval_km": None},
        {"name": "Радиатор охлаждения", "interval_km": None},
        {"name": "Радиатор печки", "interval_km": None},
        {"name": "Патрубки охлаждения", "interval_km": None},
        {"name": "Водяная помпа", "interval_km": 120000},
        {"name": "Расширительный бачок", "interval_km": None},
        {"name": "Антифриз", "interval_km": 60000},
    ],
}


# ===================== КАТАЛОГ АВТОМОБИЛЕЙ =====================
VEHICLES = [
    # -------------------------------------------------- AUDI 80 B3
    {"key": "audi_80_b3_16_abm_mt", "make": "Audi", "model": "80", "generation": "B3 (1986–1991)",
     "year_from": 1986, "year_to": 1991,
     "engine": "1.6 бензин", "engine_code": "ABM", "fuel_type": "petrol", "transmission": "MT",
     "config_label": "1.6 (ABM), МКПП",
     "common_issues": [
         "Неустойчивые холостые из-за загрязнения дросселя/моно-впрыска.",
         "Трещины патрубков впуска — подсос воздуха.",
         "Износ передних шаровых и рулевых наконечников.",
         "Коррозия тормозных трубок и закисание суппортов.",
     ],
     "parts_overrides": {
         "Двигатель": {
             "Ремень ГРМ": {"oem": "ContiTech CT638", "spec": "Зубчатый"},
             "Свечи зажигания": {"oem": "Bosch WR7DC+", "spec": "4 шт., зазор 0.7 мм"},
             "Моторное масло": {"spec": "10W-40, 3.5 л"},
         },
         "Тормозная система": {
             "Передние тормозные диски": {"spec": "Ø256 мм, вентилируемые"},
             "Тормозная жидкость": {"spec": "DOT 4, 0.5 л"},
         },
         "Охлаждение": {"Антифриз": {"spec": "G11, 7 л"}},
     }},
    {"key": "audi_80_b3_18_dz_mt", "make": "Audi", "model": "80", "generation": "B3 (1986–1991)",
     "year_from": 1986, "year_to": 1991,
     "engine": "1.8 бензин", "engine_code": "DZ", "fuel_type": "petrol", "transmission": "MT",
     "config_label": "1.8 (DZ), МКПП",
     "common_issues": ["Аналогично 1.6, плюс повышенный расход масла на возрастных экземплярах."],
     "parts_overrides": {
         "Двигатель": {"Ремень ГРМ": {"oem": "ContiTech CT690"}, "Моторное масло": {"spec": "10W-40, 3.7 л"}},
         "Охлаждение": {"Антифриз": {"spec": "G11, 7 л"}},
     }},

    # -------------------------------------------------- AUDI A4 B5
    {"key": "audi_a4_b5_16_adp_mt", "make": "Audi", "model": "A4", "generation": "B5 (1994–2001)",
     "year_from": 1994, "year_to": 2001,
     "engine": "1.6 бензин", "engine_code": "ADP", "fuel_type": "petrol", "transmission": "MT",
     "config_label": "1.6 (ADP), МКПП",
     "common_issues": ["Зависание оборотов, загрязнение дросселя.", "Износ рычагов подвески (4 рычага на сторону)."],
     "parts_overrides": {
         "Двигатель": {"Ремень ГРМ": {"oem": "ContiTech CT874"}, "Моторное масло": {"spec": "5W-40, 3.5 л"}},
         "Охлаждение": {"Антифриз": {"spec": "G12, 6 л"}},
     }},
    {"key": "audi_a4_b5_18_adr_at", "make": "Audi", "model": "A4", "generation": "B5 (1994–2001)",
     "year_from": 1994, "year_to": 2001,
     "engine": "1.8 бензин", "engine_code": "ADR", "fuel_type": "petrol", "transmission": "AT",
     "config_label": "1.8 20V (ADR), АКПП",
     "common_issues": ["Течи масла по сальникам.", "Проблемы с АКПП ZF 5HP — рывки, задержки."],
     "parts_overrides": {
         "Двигатель": {"Ремень ГРМ": {"oem": "ContiTech CT874"}, "Моторное масло": {"spec": "5W-40, 4.0 л"}},
         "Трансмиссия": {"ATF (масло АКПП)": {"spec": "ZF LifeguardFluid 5, 9 л"}},
         "Охлаждение": {"Антифриз": {"spec": "G12, 6 л"}},
     }},

    # -------------------------------------------------- AUDI A6 C5
    {"key": "audi_a6_c5_24_aps_at", "make": "Audi", "model": "A6", "generation": "C5 (1997–2004)",
     "year_from": 1997, "year_to": 2004,
     "engine": "2.4 V6 бензин", "engine_code": "APS", "fuel_type": "petrol", "transmission": "AT",
     "config_label": "2.4 V6 (APS), АКПП",
     "common_issues": [
         "Треск гидронатяжителей цепи ГРМ на холодную.",
         "Утечки масла по сальникам и клапанным крышкам.",
         "Рывки АКПП ZF 5HP19 без регулярной замены ATF.",
     ],
     "parts_overrides": {
         "Двигатель": {"Свечи зажигания": {"oem": "NGK BKR6EKUB", "spec": "6 шт."}, "Моторное масло": {"spec": "5W-40, 6 л"}},
         "Трансмиссия": {"ATF (масло АКПП)": {"spec": "ZF LifeguardFluid 5, 9 л"}},
         "Охлаждение": {"Антифриз": {"spec": "G12+, 6 л"}},
     }},
    {"key": "audi_a6_c5_28_amx_mt", "make": "Audi", "model": "A6", "generation": "C5 (1997–2004)",
     "year_from": 1997, "year_to": 2004,
     "engine": "2.8 V6 бензин", "engine_code": "AMX", "fuel_type": "petrol", "transmission": "MT",
     "config_label": "2.8 V6 (AMX), МКПП",
     "common_issues": ["Растяжение цепи ГРМ после 200 тыс. км.", "Повышенный расход масла."],
     "parts_overrides": {
         "Двигатель": {"Свечи зажигания": {"spec": "6 шт."}, "Моторное масло": {"spec": "5W-40, 6.5 л"}},
         "Охлаждение": {"Антифриз": {"spec": "G12+, 7 л"}},
     }},

    # -------------------------------------------------- AUDI A8 D2
    {"key": "audi_a8_d2_37_akc_at", "make": "Audi", "model": "A8", "generation": "D2 (1994–2002)",
     "year_from": 1994, "year_to": 2002,
     "engine": "3.7 V8 бензин", "engine_code": "AKC", "fuel_type": "petrol", "transmission": "AT",
     "config_label": "3.7 V8 (AKC), АКПП",
     "common_issues": [
         "Обрыв ремня ГРМ — гнёт клапаны. Строго каждые 90–120 тыс. км.",
         "Утечки из теплообменника АКПП.",
         "Стук коленвала после 300 тыс. км.",
     ],
     "parts_overrides": {
         "Двигатель": {"Ремень ГРМ": {"oem": "ContiTech CT1003"}, "Свечи зажигания": {"spec": "8 шт."}, "Моторное масло": {"spec": "5W-40, 7 л"}},
         "Трансмиссия": {"ATF (масло АКПП)": {"spec": "ZF LifeguardFluid 5, 10 л"}},
         "Охлаждение": {"Антифриз": {"spec": "G12, 10 л"}},
     }},

    # -------------------------------------------------- VW GOLF 4
    {"key": "vw_golf_4_14_ahw_mt", "make": "Volkswagen", "model": "Golf", "generation": "IV (1997–2003)",
     "year_from": 1997, "year_to": 2003,
     "engine": "1.4 16V бензин", "engine_code": "AHW", "fuel_type": "petrol", "transmission": "MT",
     "config_label": "1.4 16V (AHW), МКПП",
     "common_issues": ["Пластиковые фланцы системы охлаждения трескаются.", "Износ катушки зажигания."],
     "parts_overrides": {
         "Двигатель": {"Ремень ГРМ": {"oem": "ContiTech CT1077"}, "Моторное масло": {"spec": "5W-40, 3.2 л"}},
         "Охлаждение": {"Антифриз": {"spec": "G12, 5 л"}},
     }},
    {"key": "vw_golf_4_16_akl_mt", "make": "Volkswagen", "model": "Golf", "generation": "IV (1997–2003)",
     "year_from": 1997, "year_to": 2003,
     "engine": "1.6 бензин", "engine_code": "AKL", "fuel_type": "petrol", "transmission": "MT",
     "config_label": "1.6 (AKL), МКПП",
     "common_issues": ["Проблемы с адаптацией дросселя.", "Трещины катушки, пробой ВВ-проводов."],
     "parts_overrides": {
         "Двигатель": {"Ремень ГРМ": {"oem": "ContiTech CT690"}, "Моторное масло": {"spec": "5W-40, 4 л"}},
         "Охлаждение": {"Антифриз": {"spec": "G12, 6 л"}},
     }},
    {"key": "vw_golf_4_19_tdi_ahu_mt", "make": "Volkswagen", "model": "Golf", "generation": "IV (1997–2003)",
     "year_from": 1997, "year_to": 2003,
     "engine": "1.9 TDI дизель", "engine_code": "AHU", "fuel_type": "diesel", "transmission": "MT",
     "config_label": "1.9 TDI (AHU), МКПП",
     "common_issues": ["Износ ТНВД и форсунок.", "Загрязнение EGR и впускного коллектора.", "Проблемы с турбиной после 250 тыс. км."],
     "parts_overrides": {
         "Двигатель": {"Ремень ГРМ": {"oem": "ContiTech CT881"}, "Моторное масло": {"spec": "5W-40, 4.3 л"}},
         "Охлаждение": {"Антифриз": {"spec": "G12, 6 л"}},
     }},

    # -------------------------------------------------- VW PASSAT B5
    {"key": "vw_passat_b5_18_adr_mt", "make": "Volkswagen", "model": "Passat", "generation": "B5 (1996–2005)",
     "year_from": 1996, "year_to": 2005,
     "engine": "1.8 20V бензин", "engine_code": "ADR", "fuel_type": "petrol", "transmission": "MT",
     "config_label": "1.8 20V (ADR), МКПП",
     "common_issues": ["Течи масла из-под клапанной крышки.", "Проблемы с расходомером (ДМРВ)."],
     "parts_overrides": {
         "Двигатель": {"Ремень ГРМ": {"oem": "ContiTech CT874"}, "Моторное масло": {"spec": "5W-40, 4 л"}},
         "Охлаждение": {"Антифриз": {"spec": "G12, 6 л"}},
     }},
    {"key": "vw_passat_b5_19_tdi_afn_at", "make": "Volkswagen", "model": "Passat", "generation": "B5 (1996–2005)",
     "year_from": 1996, "year_to": 2005,
     "engine": "1.9 TDI дизель", "engine_code": "AFN", "fuel_type": "diesel", "transmission": "AT",
     "config_label": "1.9 TDI (AFN), АКПП",
     "common_issues": ["Износ ДМРВ, клапана EGR.", "Рывки АКПП без замены ATF."],
     "parts_overrides": {
         "Двигатель": {"Ремень ГРМ": {"oem": "ContiTech CT881"}, "Моторное масло": {"spec": "5W-40, 4.3 л"}},
         "Трансмиссия": {"ATF (масло АКПП)": {"spec": "ZF LifeguardFluid 5, 9 л"}},
         "Охлаждение": {"Антифриз": {"spec": "G12, 6 л"}},
     }},

    # -------------------------------------------------- VW TOUAREG 7L
    {"key": "vw_touareg_7l_32_bmv_at", "make": "Volkswagen", "model": "Touareg", "generation": "7L (2002–2010)",
     "year_from": 2002, "year_to": 2010,
     "engine": "3.2 V6 бензин", "engine_code": "BMV", "fuel_type": "petrol", "transmission": "AT",
     "config_label": "3.2 V6 (BMV), АКПП",
     "common_issues": [
         "Задиры в цилиндрах, повышенный расход масла.",
         "Растяжение цепи ГРМ, риск перескока.",
         "Течи теплообменника АКПП и отказы мехатроника.",
     ],
     "parts_overrides": {
         "Двигатель": {"Цепь ГРМ": {"oem": "INA 559 0023 10"}, "Свечи зажигания": {"spec": "6 шт."}, "Моторное масло": {"spec": "5W-40, 6.5 л"}},
         "Трансмиссия": {"ATF (масло АКПП)": {"spec": "JWS 3309, 9 л"}},
         "Охлаждение": {"Антифриз": {"spec": "G12++, 10 л"}},
     }},
    {"key": "vw_touareg_7l_30_tdi_casa_at", "make": "Volkswagen", "model": "Touareg", "generation": "7L (2002–2010)",
     "year_from": 2002, "year_to": 2010,
     "engine": "3.0 TDI V6 дизель", "engine_code": "CASA", "fuel_type": "diesel", "transmission": "AT",
     "config_label": "3.0 TDI (CASA), АКПП",
     "common_issues": ["Проблемы с ТНВД, форсунками (Bosch CP4).", "Загрязнение сажевого фильтра."],
     "parts_overrides": {
         "Двигатель": {"Цепь ГРМ": {"oem": "INA 559 0023 10"}, "Моторное масло": {"spec": "5W-30, 7.5 л"}},
         "Трансмиссия": {"ATF (масло АКПП)": {"spec": "JWS 3309, 9 л"}},
         "Охлаждение": {"Антифриз": {"spec": "G12++, 10 л"}},
     }},

    # -------------------------------------------------- BMW E36
    {"key": "bmw_e36_316i_m40_mt", "make": "BMW", "model": "3 Series", "generation": "E36 (1990–2000)",
     "year_from": 1990, "year_to": 2000,
     "engine": "1.6 бензин", "engine_code": "M40", "fuel_type": "petrol", "transmission": "MT",
     "config_label": "1.6 (M40), МКПП",
     "common_issues": ["Течи масла по прокладкам.", "Трещины пластиковых фланцев ОЖ."],
     "parts_overrides": {
         "Двигатель": {"Ремень ГРМ": {"oem": "ContiTech CT874"}, "Моторное масло": {"spec": "5W-40, 4 л"}},
         "Охлаждение": {"Антифриз": {"spec": "G48 (синий), 7 л"}},
     }},
    {"key": "bmw_e36_318i_m43_mt", "make": "BMW", "model": "3 Series", "generation": "E36 (1990–2000)",
     "year_from": 1990, "year_to": 2000,
     "engine": "1.8 бензин", "engine_code": "M43", "fuel_type": "petrol", "transmission": "MT",
     "config_label": "1.8 (M43), МКПП",
     "common_issues": ["Стук гидрокомпенсаторов на холодную.", "Течи прокладки ГБЦ."],
     "parts_overrides": {
         "Двигатель": {"Цепь ГРМ": {"oem": "INA 553 0186 10"}, "Свечи зажигания": {"oem": "NGK BKR6EK"}, "Моторное масло": {"spec": "5W-40, 4 л"}},
         "Охлаждение": {"Антифриз": {"spec": "G48 (синий), 7 л"}},
     }},

    # -------------------------------------------------- BMW E46
    {"key": "bmw_e46_318i_n42_mt", "make": "BMW", "model": "3 Series", "generation": "E46 (1998–2006)",
     "year_from": 1998, "year_to": 2006,
     "engine": "1.8 бензин", "engine_code": "N42", "fuel_type": "petrol", "transmission": "MT",
     "config_label": "1.8 (N42), МКПП",
     "common_issues": ["Износ цепи ГРМ и натяжителя.", "Течи масла по сальникам."],
     "parts_overrides": {
         "Двигатель": {"Цепь ГРМ": {"oem": "INA 553 0186 10"}, "Моторное масло": {"spec": "5W-30, 4.5 л"}},
         "Охлаждение": {"Антифриз": {"spec": "G48 (синий), 8 л"}},
     }},
    {"key": "bmw_e46_320d_m47_at", "make": "BMW", "model": "3 Series", "generation": "E46 (1998–2006)",
     "year_from": 1998, "year_to": 2006,
     "engine": "2.0 дизель", "engine_code": "M47", "fuel_type": "diesel", "transmission": "AT",
     "config_label": "2.0d (M47), АКПП",
     "common_issues": ["Проблемы с ТНВД и турбиной.", "Загрязнение EGR."],
     "parts_overrides": {
         "Двигатель": {"Цепь ГРМ": {"oem": "INA 553 0186 10"}, "Моторное масло": {"spec": "5W-30, 5.5 л"}},
         "Трансмиссия": {"ATF (масло АКПП)": {"spec": "ZF LifeguardFluid 5, 9 л"}},
         "Охлаждение": {"Антифриз": {"spec": "G48 (синий), 8 л"}},
     }},

    # -------------------------------------------------- TOYOTA COROLLA E120
    {"key": "toyota_corolla_e120_16_3zz_mt", "make": "Toyota", "model": "Corolla", "generation": "E120 (2002–2008)",
     "year_from": 2002, "year_to": 2008,
     "engine": "1.6 бензин", "engine_code": "3ZZ-FE", "fuel_type": "petrol", "transmission": "MT",
     "config_label": "1.6 (3ZZ-FE), МКПП",
     "common_issues": ["Повышенный расход масла после 200 тыс. км.", "Проблемы с катушками зажигания."],
     "parts_overrides": {
         "Двигатель": {"Цепь ГРМ": {"oem": "Toyota 13506-22030"}, "Свечи зажигания": {"oem": "Denso K16HR-U11"}, "Моторное масло": {"spec": "5W-30, 4.2 л"}},
         "Охлаждение": {"Антифриз": {"spec": "Toyota SLLC (розовый), 6 л"}},
     }},
    {"key": "toyota_corolla_e120_14_4zz_mt", "make": "Toyota", "model": "Corolla", "generation": "E120 (2002–2008)",
     "year_from": 2002, "year_to": 2008,
     "engine": "1.4 бензин", "engine_code": "4ZZ-FE", "fuel_type": "petrol", "transmission": "MT",
     "config_label": "1.4 (4ZZ-FE), МКПП",
     "common_issues": ["Расход масла на возрастных экземплярах."],
     "parts_overrides": {
         "Двигатель": {"Цепь ГРМ": {"oem": "Toyota 13506-22030"}, "Моторное масло": {"spec": "5W-30, 3.8 л"}},
         "Охлаждение": {"Антифриз": {"spec": "Toyota SLLC, 6 л"}},
     }},

    # -------------------------------------------------- TOYOTA CAMRY XV30
    {"key": "toyota_camry_xv30_24_2az_at", "make": "Toyota", "model": "Camry", "generation": "XV30 (2001–2006)",
     "year_from": 2001, "year_to": 2006,
     "engine": "2.4 бензин", "engine_code": "2AZ-FE", "fuel_type": "petrol", "transmission": "AT",
     "config_label": "2.4 (2AZ-FE), АКПП",
     "common_issues": ["Рост расхода масла после 200 тыс. км.", "Проблемы с датчиками кислорода."],
     "parts_overrides": {
         "Двигатель": {"Цепь ГРМ": {"oem": "Toyota 13506-28010"}, "Моторное масло": {"spec": "5W-30, 4.3 л"}},
         "Трансмиссия": {"ATF (масло АКПП)": {"spec": "Toyota WS, 8 л"}},
         "Охлаждение": {"Антифриз": {"spec": "Toyota SLLC, 6.5 л"}},
     }},

    # -------------------------------------------------- MAZDA 6 GG
    {"key": "mazda_6_gg_20_lf_mt", "make": "Mazda", "model": "6", "generation": "GG (2002–2008)",
     "year_from": 2002, "year_to": 2008,
     "engine": "2.0 бензин", "engine_code": "LF", "fuel_type": "petrol", "transmission": "MT",
     "config_label": "2.0 (LF), МКПП",
     "common_issues": ["Трещины впускного коллектора (пластик).", "Шум цепи ГРМ после 200 тыс. км."],
     "parts_overrides": {
         "Двигатель": {"Цепь ГРМ": {"oem": "INA 553 0186 10"}, "Свечи зажигания": {"oem": "NGK ILTR5A-13G"}, "Моторное масло": {"spec": "5W-30, 4.3 л"}},
         "Охлаждение": {"Антифриз": {"spec": "FL22, 7 л"}},
     }},
    {"key": "mazda_6_gg_23_l3_at", "make": "Mazda", "model": "6", "generation": "GG (2002–2008)",
     "year_from": 2002, "year_to": 2008,
     "engine": "2.3 бензин", "engine_code": "L3", "fuel_type": "petrol", "transmission": "AT",
     "config_label": "2.3 (L3), АКПП",
     "common_issues": ["Повышенный расход масла.", "Рывки АКПП без замены ATF."],
     "parts_overrides": {
         "Двигатель": {"Цепь ГРМ": {"oem": "INA 553 0186 10"}, "Моторное масло": {"spec": "5W-30, 4.5 л"}},
         "Трансмиссия": {"ATF (масло АКПП)": {"spec": "Mazda M5, 8 л"}},
         "Охлаждение": {"Антифриз": {"spec": "FL22, 7.5 л"}},
     }},

    # -------------------------------------------------- FORD FOCUS 1
    {"key": "ford_focus_1_16_zetec_mt", "make": "Ford", "model": "Focus", "generation": "I (1998–2004)",
     "year_from": 1998, "year_to": 2004,
     "engine": "1.6 бензин", "engine_code": "Zetec", "fuel_type": "petrol", "transmission": "MT",
     "config_label": "1.6 Zetec, МКПП",
     "common_issues": ["Проблемы с катушкой зажигания.", "Износ подушек двигателя."],
     "parts_overrides": {
         "Двигатель": {"Ремень ГРМ": {"oem": "Gates 5498XS"}, "Свечи зажигания": {"oem": "Motorcraft AYFS22C"}, "Моторное масло": {"spec": "5W-30, 4 л"}},
         "Охлаждение": {"Антифриз": {"spec": "Ford Super Plus, 6 л"}},
     }},
    {"key": "ford_focus_1_18_tdci_mt", "make": "Ford", "model": "Focus", "generation": "I (1998–2004)",
     "year_from": 1998, "year_to": 2004,
     "engine": "1.8 TDCi дизель", "engine_code": "FFDA", "fuel_type": "diesel", "transmission": "MT",
     "config_label": "1.8 TDCi (FFDA), МКПП",
     "common_issues": ["Проблемы с ТНВД и форсунками.", "Загрязнение EGR."],
     "parts_overrides": {
         "Двигатель": {"Ремень ГРМ": {"oem": "Gates 5588XS"}, "Моторное масло": {"spec": "5W-30, 4.5 л"}},
         "Охлаждение": {"Антифриз": {"spec": "Ford Super Plus, 6 л"}},
     }},

    # -------------------------------------------------- RENAULT MEGANE II
    {"key": "renault_megane_2_16_k4m_mt", "make": "Renault", "model": "Megane", "generation": "II (2002–2008)",
     "year_from": 2002, "year_to": 2008,
     "engine": "1.6 16V бензин", "engine_code": "K4M", "fuel_type": "petrol", "transmission": "MT",
     "config_label": "1.6 16V (K4M), МКПП",
     "common_issues": ["Отказы катушек зажигания (80–120 тыс. км).", "Износ фазорегулятора — треск на холодную."],
     "parts_overrides": {
         "Двигатель": {"Ремень ГРМ": {"oem": "Gates 5678XS"}, "Моторное масло": {"spec": "5W-40, 4.5 л"}},
         "Охлаждение": {"Антифриз": {"spec": "Renault Glaceol RX, 6 л"}},
     }},

    # -------------------------------------------------- SKODA OCTAVIA TOUR
    {"key": "skoda_octavia_tour_16_bfq_mt", "make": "Skoda", "model": "Octavia", "generation": "Tour (1996–2010)",
     "year_from": 1996, "year_to": 2010,
     "engine": "1.6 бензин", "engine_code": "BFQ", "fuel_type": "petrol", "transmission": "MT",
     "config_label": "1.6 (BFQ), МКПП",
     "common_issues": ["Зависание оборотов, загрязнение дросселя.", "Износ катушки зажигания."],
     "parts_overrides": {
         "Двигатель": {"Ремень ГРМ": {"oem": "ContiTech CT1077"}, "Моторное масло": {"spec": "5W-40, 4.5 л"}},
         "Охлаждение": {"Антифриз": {"spec": "G12, 6 л"}},
     }},
    {"key": "skoda_octavia_tour_18_agn_mt", "make": "Skoda", "model": "Octavia", "generation": "Tour (1996–2010)",
     "year_from": 1996, "year_to": 2010,
     "engine": "1.8 20V бензин", "engine_code": "AGN", "fuel_type": "petrol", "transmission": "MT",
     "config_label": "1.8 20V (AGN), МКПП",
     "common_issues": ["Течи масла по прокладкам.", "Износ гидрокомпенсаторов."],
     "parts_overrides": {
         "Двигатель": {"Ремень ГРМ": {"oem": "ContiTech CT874"}, "Моторное масло": {"spec": "5W-40, 4.2 л"}},
         "Охлаждение": {"Антифриз": {"spec": "G12, 6 л"}},
     }},

    # -------------------------------------------------- HONDA CIVIC VI
    {"key": "honda_civic_vi_16_d16y7_mt", "make": "Honda", "model": "Civic", "generation": "VI (1995–2001)",
     "year_from": 1995, "year_to": 2001,
     "engine": "1.6 бензин", "engine_code": "D16Y7", "fuel_type": "petrol", "transmission": "MT",
     "config_label": "1.6 (D16Y7), МКПП",
     "common_issues": ["Течи масла по сальникам.", "Износ трамблёра и ВВ-проводов."],
     "parts_overrides": {
         "Двигатель": {"Ремень ГРМ": {"oem": "Gates 5498XS"}, "Свечи зажигания": {"oem": "NGK BKR6E-11"}, "Моторное масло": {"spec": "5W-30, 3.8 л"}},
         "Охлаждение": {"Антифриз": {"spec": "Honda Type 2, 5 л"}},
     }},

    # -------------------------------------------------- FIAT BRAVO 182
    {"key": "fiat_bravo_182_14_mt", "make": "Fiat", "model": "Bravo", "generation": "182 (1995–2001)",
     "year_from": 1995, "year_to": 2001,
     "engine": "1.4 бензин", "engine_code": "182A3", "fuel_type": "petrol", "transmission": "MT",
     "config_label": "1.4 (182A3), МКПП",
     "common_issues": ["Износ кулачков распредвала.", "Проблемы с катушкой зажигания."],
     "parts_overrides": {
         "Двигатель": {"Ремень ГРМ": {"oem": "ContiTech CT669"}, "Моторное масло": {"spec": "10W-40, 3.5 л"}},
         "Охлаждение": {"Антифриз": {"spec": "Paraflu 11, 6 л"}},
     }},

    # -------------------------------------------------- OPEL ASTRA G
    {"key": "opel_astra_g_16_z16se_mt", "make": "Opel", "model": "Astra", "generation": "G (1998–2005)",
     "year_from": 1998, "year_to": 2005,
     "engine": "1.6 бензин", "engine_code": "Z16SE", "fuel_type": "petrol", "transmission": "MT",
     "config_label": "1.6 (Z16SE), МКПП",
     "common_issues": ["Течи масла по прокладке клапанной крышки.", "Проблемы с катушкой зажигания."],
     "parts_overrides": {
         "Двигатель": {"Ремень ГРМ": {"oem": "Gates 5498XS"}, "Свечи зажигания": {"oem": "Bosch FR7DC+"}, "Моторное масло": {"spec": "5W-30, 4 л"}},
         "Охлаждение": {"Антифриз": {"spec": "GM DexCool, 6 л"}},
     }},
    {"key": "opel_astra_g_18_z18xe_mt", "make": "Opel", "model": "Astra", "generation": "G (1998–2005)",
     "year_from": 1998, "year_to": 2005,
     "engine": "1.8 бензин", "engine_code": "Z18XE", "fuel_type": "petrol", "transmission": "MT",
     "config_label": "1.8 (Z18XE), МКПП",
     "common_issues": ["Течи сальников.", "Износ катушки зажигания."],
     "parts_overrides": {
         "Двигатель": {"Ремень ГРМ": {"oem": "Gates 5498XS"}, "Моторное масло": {"spec": "5W-30, 4.3 л"}},
         "Охлаждение": {"Антифриз": {"spec": "GM DexCool, 6 л"}},
     }},

    # -------------------------------------------------- PEUGEOT 307
    {"key": "peugeot_307_16_tu5jp4_mt", "make": "Peugeot", "model": "307", "generation": "I (2001–2008)",
     "year_from": 2001, "year_to": 2008,
     "engine": "1.6 16V бензин", "engine_code": "TU5JP4", "fuel_type": "petrol", "transmission": "MT",
     "config_label": "1.6 16V (TU5JP4), МКПП",
     "common_issues": ["Проблемы с катушкой зажигания.", "Износ опор двигателя."],
     "parts_overrides": {
         "Двигатель": {"Ремень ГРМ": {"oem": "Gates 5614XS"}, "Свечи зажигания": {"oem": "Bosch FR7DC+"}, "Моторное масло": {"spec": "5W-30, 4 л"}},
         "Охлаждение": {"Антифриз": {"spec": "Peugeot Revkogel 2000, 6 л"}},
     }},

    # -------------------------------------------------- HYUNDAI SOLARIS
    {"key": "hyundai_solaris_16_g4fc_mt", "make": "Hyundai", "model": "Solaris", "generation": "I (2010–2017)",
     "year_from": 2010, "year_to": 2017,
     "engine": "1.6 бензин", "engine_code": "G4FC", "fuel_type": "petrol", "transmission": "MT",
     "config_label": "1.6 (G4FC), МКПП",
     "common_issues": ["Задиры в цилиндрах и повышенный расход масла после 150 тыс. км.", "Износ цепи ГРМ."],
     "parts_overrides": {
         "Двигатель": {"Цепь ГРМ": {"oem": "Hyundai 24321-2B000"}, "Моторное масло": {"spec": "5W-30, 3.6 л"}},
         "Охлаждение": {"Антифриз": {"spec": "Hyundai Coolant, 5 л"}},
     }},

    # -------------------------------------------------- KIA RIO III
    {"key": "kia_rio_3_16_g4fc_mt", "make": "Kia", "model": "Rio", "generation": "III (2011–2017)",
     "year_from": 2011, "year_to": 2017,
     "engine": "1.6 бензин", "engine_code": "G4FC", "fuel_type": "petrol", "transmission": "MT",
     "config_label": "1.6 (G4FC), МКПП",
     "common_issues": ["Аналогично Hyundai Solaris: задиры, расход масла."],
     "parts_overrides": {
         "Двигатель": {"Цепь ГРМ": {"oem": "Hyundai 24321-2B000"}, "Моторное масло": {"spec": "5W-30, 3.6 л"}},
         "Охлаждение": {"Антифриз": {"spec": "Kia Coolant, 5 л"}},
     }},

    # -------------------------------------------------- NISSAN ALMERA N16
    {"key": "nissan_almera_n16_15_qg15_mt", "make": "Nissan", "model": "Almera", "generation": "N16 (2000–2006)",
     "year_from": 2000, "year_to": 2006,
     "engine": "1.5 бензин", "engine_code": "QG15", "fuel_type": "petrol", "transmission": "MT",
     "config_label": "1.5 (QG15), МКПП",
     "common_issues": ["Износ цепи ГРМ и натяжителя.", "Течи масла по сальникам."],
     "parts_overrides": {
         "Двигатель": {"Цепь ГРМ": {"oem": "INA 553 0186 10"}, "Моторное масло": {"spec": "5W-30, 3.5 л"}},
         "Охлаждение": {"Антифриз": {"spec": "Nissan L248, 6 л"}},
     }},

    # -------------------------------------------------- MERCEDES W202 C180
    {"key": "mercedes_w202_c180_18_m111_mt", "make": "Mercedes-Benz", "model": "C-Class", "generation": "W202 (1993–2000)",
     "year_from": 1993, "year_to": 2000,
     "engine": "1.8 бензин", "engine_code": "M111", "fuel_type": "petrol", "transmission": "MT",
     "config_label": "C180 (M111), МКПП",
     "common_issues": ["Проблемы с ДМРВ (расходомером).", "Течи масла по сальникам."],
     "parts_overrides": {
         "Двигатель": {"Цепь ГРМ": {"oem": "INA 553 0186 10"}, "Моторное масло": {"spec": "5W-40, 5.5 л"}},
         "Охлаждение": {"Антифриз": {"spec": "MB 325.0, 7.5 л"}},
     }},
    
    # -------------------------------------------------- TOYOTA
    {"key": "toyota_camry_xv50_25_2ar_at", "make": "Toyota", "model": "Camry", "generation": "XV50 (2011–2018)",
     "year_from": 2011, "year_to": 2018, "engine": "2.5 бензин", "engine_code": "2AR-FE",
     "fuel_type": "petrol", "transmission": "AT", "config_label": "2.5 (2AR-FE), АКПП",
     "common_issues": ["Расход масла на высоких пробегах.", "Проблемы с датчиком коленвала."],
     "parts_overrides": {"Двигатель": {"Моторное масло": {"spec": "0W-20, 4.4 л"}},
                         "Трансмиссия": {"ATF (масло АКПП)": {"spec": "Toyota WS, 7.5 л"}},
                         "Охлаждение": {"Антифриз": {"spec": "Toyota SLLC, 6.5 л"}}}},

    {"key": "toyota_corolla_e150_16_1zr_mt", "make": "Toyota", "model": "Corolla", "generation": "E150 (2006–2013)",
     "year_from": 2006, "year_to": 2013, "engine": "1.6 бензин", "engine_code": "1ZR-FE",
     "fuel_type": "petrol", "transmission": "MT", "config_label": "1.6 (1ZR-FE), МКПП",
     "common_issues": ["Расход масла после 200 тыс. км.", "Катушки зажигания."],
     "parts_overrides": {"Двигатель": {"Моторное масло": {"spec": "5W-30, 4.2 л"}},
                         "Охлаждение": {"Антифриз": {"spec": "Toyota SLLC, 6 л"}}}},

    {"key": "toyota_rav4_xa30_20_1az_at", "make": "Toyota", "model": "RAV4", "generation": "XA30 (2005–2012)",
     "year_from": 2005, "year_to": 2012, "engine": "2.0 бензин", "engine_code": "1AZ-FE",
     "fuel_type": "petrol", "transmission": "AT", "config_label": "2.0 (1AZ-FE), АКПП",
     "common_issues": ["Расход масла после 200 тыс. км.", "Проблемы с муфтой полного привода."],
     "parts_overrides": {"Двигатель": {"Моторное масло": {"spec": "5W-30, 4.3 л"}},
                         "Трансмиссия": {"ATF (масло АКПП)": {"spec": "Toyota WS, 7.5 л"},
                                         "Дифференциал (масло)": {"spec": "75W-90, 1.1 л"}},
                         "Охлаждение": {"Антифриз": {"spec": "Toyota SLLC, 6.8 л"}}}},

    # -------------------------------------------------- HONDA
    {"key": "honda_accord_cm_24_k24_at", "make": "Honda", "model": "Accord", "generation": "CM (2003–2007)",
     "year_from": 2003, "year_to": 2007, "engine": "2.4 бензин", "engine_code": "K24",
     "fuel_type": "petrol", "transmission": "AT", "config_label": "2.4 (K24), АКПП",
     "common_issues": ["Расход масла после 200 тыс. км.", "Износ опор двигателя."],
     "parts_overrides": {"Двигатель": {"Цепь ГРМ": {"oem": "Honda 14401-RBB-004"}, "Моторное масло": {"spec": "5W-30, 4.2 л"}},
                         "Трансмиссия": {"ATF (масло АКПП)": {"spec": "Honda DW-1, 7 л"}},
                         "Охлаждение": {"Антифриз": {"spec": "Honda Type 2, 6.5 л"}}}},

    {"key": "honda_crv_re_20_k20_at", "make": "Honda", "model": "CR-V", "generation": "RE (2007–2012)",
     "year_from": 2007, "year_to": 2012, "engine": "2.0 бензин", "engine_code": "K20",
     "fuel_type": "petrol", "transmission": "AT", "config_label": "2.0 (K20), АКПП",
     "common_issues": ["Износ пыльников ШРУСов.", "Течи масла."],
     "parts_overrides": {"Двигатель": {"Цепь ГРМ": {"oem": "Honda 14401-RBB-004"}, "Моторное масло": {"spec": "5W-30, 4.5 л"}},
                         "Охлаждение": {"Антифриз": {"spec": "Honda Type 2, 6.9 л"}}}},

    # -------------------------------------------------- NISSAN
    {"key": "nissan_qashqai_j10_16_hr16_mt", "make": "Nissan", "model": "Qashqai", "generation": "J10 (2007–2013)",
     "year_from": 2007, "year_to": 2013, "engine": "1.6 бензин", "engine_code": "HR16DE",
     "fuel_type": "petrol", "transmission": "MT", "config_label": "1.6 (HR16DE), МКПП",
     "common_issues": ["Износ цепи ГРМ после 150 тыс. км.", "Течи сальников."],
     "parts_overrides": {"Двигатель": {"Цепь ГРМ": {"oem": "Nissan 13028-ED000"}, "Моторное масло": {"spec": "5W-30, 4.3 л"}},
                         "Охлаждение": {"Антифриз": {"spec": "Nissan L248, 6.9 л"}}}},

    {"key": "nissan_xtrail_t31_20_mr20_at", "make": "Nissan", "model": "X-Trail", "generation": "T31 (2007–2014)",
     "year_from": 2007, "year_to": 2014, "engine": "2.0 бензин", "engine_code": "MR20DE",
     "fuel_type": "petrol", "transmission": "AT", "config_label": "2.0 (MR20DE), CVT",
     "common_issues": ["Перегрев вариатора.", "Расход масла после 200 тыс. км."],
     "parts_overrides": {"Двигатель": {"Цепь ГРМ": {"oem": "Nissan 13028-JA00A"}, "Моторное масло": {"spec": "5W-30, 4.4 л"}},
                         "Трансмиссия": {"ATF (масло АКПП)": {"spec": "NS-2 CVT Fluid, 8 л"}},
                         "Охлаждение": {"Антифриз": {"spec": "Nissan L248, 7 л"}}}},

    # -------------------------------------------------- MITSUBISHI
    {"key": "mitsubishi_lancer_x_18_4b10_mt", "make": "Mitsubishi", "model": "Lancer", "generation": "X (2007–2017)",
     "year_from": 2007, "year_to": 2017, "engine": "1.8 бензин", "engine_code": "4B10",
     "fuel_type": "petrol", "transmission": "MT", "config_label": "1.8 (4B10), МКПП",
     "common_issues": ["Задиры в цилиндрах, расход масла.", "Износ цепи ГРМ."],
     "parts_overrides": {"Двигатель": {"Цепь ГРМ": {"oem": "Mitsubishi 1140A073"}, "Моторное масло": {"spec": "5W-30, 4.3 л"}},
                         "Охлаждение": {"Антифриз": {"spec": "Mitsubishi Super LLC, 6.5 л"}}}},

    {"key": "mitsubishi_outlander_xl_24_4b12_at", "make": "Mitsubishi", "model": "Outlander", "generation": "XL (2007–2012)",
     "year_from": 2007, "year_to": 2012, "engine": "2.4 бензин", "engine_code": "4B12",
     "fuel_type": "petrol", "transmission": "AT", "config_label": "2.4 (4B12), CVT",
     "common_issues": ["Перегрев вариатора при буксировке.", "Расход масла."],
     "parts_overrides": {"Двигатель": {"Цепь ГРМ": {"oem": "Mitsubishi 1140A073"}, "Моторное масло": {"spec": "5W-30, 4.6 л"}},
                         "Охлаждение": {"Антифриз": {"spec": "Mitsubishi Super LLC, 7.5 л"}}}},

    # -------------------------------------------------- SUBARU
    {"key": "subaru_forester_sg_20_ej20_at", "make": "Subaru", "model": "Forester", "generation": "SG (2002–2008)",
     "year_from": 2002, "year_to": 2008, "engine": "2.0 бензин", "engine_code": "EJ20",
     "fuel_type": "petrol", "transmission": "AT", "config_label": "2.0 (EJ20), АКПП",
     "common_issues": ["Задиры в цилиндрах.", "Расход масла.", "Течи сальников."],
     "parts_overrides": {"Двигатель": {"Ремень ГРМ": {"oem": "Gates T328"}, "Моторное масло": {"spec": "5W-30, 4.5 л"}},
                         "Охлаждение": {"Антифриз": {"spec": "Subaru Super Coolant, 7 л"}}}},

    # -------------------------------------------------- HYUNDAI / KIA
    {"key": "hyundai_tucson_lm_20_g4gc_at", "make": "Hyundai", "model": "Tucson", "generation": "LM (2010–2015)",
     "year_from": 2010, "year_to": 2015, "engine": "2.0 бензин", "engine_code": "G4GC",
     "fuel_type": "petrol", "transmission": "AT", "config_label": "2.0 (G4GC), АКПП",
     "common_issues": ["Расход масла после 150 тыс. км.", "Проблемы с муфтой полного привода."],
     "parts_overrides": {"Двигатель": {"Цепь ГРМ": {"oem": "Hyundai 24321-2B000"}, "Моторное масло": {"spec": "5W-30, 4.3 л"}},
                         "Трансмиссия": {"ATF (масло АКПП)": {"spec": "Hyundai SP-IV, 7 л"}},
                         "Охлаждение": {"Антифриз": {"spec": "Hyundai Coolant, 7 л"}}}},

    {"key": "kia_sportage_sl_20_g4kd_at", "make": "Kia", "model": "Sportage", "generation": "SL (2010–2015)",
     "year_from": 2010, "year_to": 2015, "engine": "2.0 бензин", "engine_code": "G4KD",
     "fuel_type": "petrol", "transmission": "AT", "config_label": "2.0 (G4KD), АКПП",
     "common_issues": ["Задиры в цилиндрах, расход масла.", "Стук в двигателе на холодную."],
     "parts_overrides": {"Двигатель": {"Цепь ГРМ": {"oem": "Kia 24321-2B000"}, "Моторное масло": {"spec": "5W-30, 4.3 л"}},
                         "Охлаждение": {"Антифриз": {"spec": "Kia Coolant, 7 л"}}}},

    {"key": "hyundai_solaris_2_16_g4fg_at", "make": "Hyundai", "model": "Solaris", "generation": "II (2017–2022)",
     "year_from": 2017, "year_to": 2022, "engine": "1.6 бензин", "engine_code": "G4FG",
     "fuel_type": "petrol", "transmission": "AT", "config_label": "1.6 (G4FG), АКПП",
     "common_issues": ["Задиры, расход масла.", "Проблемы с катушками зажигания."],
     "parts_overrides": {"Двигатель": {"Цепь ГРМ": {"oem": "Hyundai 24321-2B000"}, "Моторное масло": {"spec": "5W-20, 3.6 л"}},
                         "Охлаждение": {"Антифриз": {"spec": "Hyundai Coolant, 5.3 л"}}}},

    # -------------------------------------------------- MAZDA
    {"key": "mazda_3_bk_16_zm_mt", "make": "Mazda", "model": "3", "generation": "BK (2003–2009)",
     "year_from": 2003, "year_to": 2009, "engine": "1.6 бензин", "engine_code": "ZM",
     "fuel_type": "petrol", "transmission": "MT", "config_label": "1.6 (ZM), МКПП",
     "common_issues": ["Течи сальников.", "Износ катушки зажигания."],
     "parts_overrides": {"Двигатель": {"Ремень ГРМ": {"oem": "Gates 5498XS"}, "Моторное масло": {"spec": "5W-30, 3.9 л"}},
                         "Охлаждение": {"Антифриз": {"spec": "Mazda FL22, 6.7 л"}}}},

    {"key": "mazda_cx5_ke_20_pe_at", "make": "Mazda", "model": "CX-5", "generation": "KE (2012–2017)",
     "year_from": 2012, "year_to": 2017, "engine": "2.0 бензин", "engine_code": "PE-VPS",
     "fuel_type": "petrol", "transmission": "AT", "config_label": "2.0 SkyActiv (PE-VPS), АКПП",
     "common_issues": ["Загрязнение клапанов (GDI).", "Проблемы с муфтой полного привода."],
     "parts_overrides": {"Двигатель": {"Цепь ГРМ": {"oem": "Mazda PE01-12-201"}, "Моторное масло": {"spec": "0W-20, 4.2 л"}},
                         "Охлаждение": {"Антифриз": {"spec": "Mazda FL22, 7.5 л"}}}},

    # -------------------------------------------------- BMW
    {"key": "bmw_e39_528i_m52_at", "make": "BMW", "model": "5 Series", "generation": "E39 (1995–2003)",
     "year_from": 1995, "year_to": 2003, "engine": "2.8 бензин", "engine_code": "M52",
     "fuel_type": "petrol", "transmission": "AT", "config_label": "528i (M52), АКПП",
     "common_issues": ["Проблемы с системой VANOS.", "Течи масла по прокладкам.", "Износ цепи ГРМ."],
     "parts_overrides": {"Двигатель": {"Цепь ГРМ": {"oem": "INA 553 0186 10"}, "Моторное масло": {"spec": "5W-40, 6.5 л"}},
                         "Трансмиссия": {"ATF (масло АКПП)": {"spec": "ZF LifeguardFluid 5, 9 л"}},
                         "Охлаждение": {"Антифриз": {"spec": "G48 (синий), 10.5 л"}}}},

    {"key": "bmw_e60_530d_m57_at", "make": "BMW", "model": "5 Series", "generation": "E60 (2003–2010)",
     "year_from": 2003, "year_to": 2010, "engine": "3.0 TDI дизель", "engine_code": "M57",
     "fuel_type": "diesel", "transmission": "AT", "config_label": "530d (M57), АКПП",
     "common_issues": ["Износ цепи ГРМ, турбины.", "Проблемы с ТНВД Bosch CP4.", "Загрязнение EGR/DPF."],
     "parts_overrides": {"Двигатель": {"Цепь ГРМ": {"oem": "INA 553 0186 10"}, "Моторное масло": {"spec": "5W-30, 7.5 л"}},
                         "Трансмиссия": {"ATF (масло АКПП)": {"spec": "ZF LifeguardFluid 6, 9 л"}},
                         "Охлаждение": {"Антифриз": {"spec": "G48 (синий), 10 л"}}}},

    {"key": "bmw_x5_e53_30_m54_at", "make": "BMW", "model": "X5", "generation": "E53 (1999–2006)",
     "year_from": 1999, "year_to": 2006, "engine": "3.0 бензин", "engine_code": "M54",
     "fuel_type": "petrol", "transmission": "AT", "config_label": "3.0i (M54), АКПП",
     "common_issues": ["Расход масла, течи.", "Проблемы с VANOS."],
     "parts_overrides": {"Двигатель": {"Цепь ГРМ": {"oem": "INA 553 0186 10"}, "Моторное масло": {"spec": "5W-40, 6.5 л"}},
                         "Трансмиссия": {"ATF (масло АКПП)": {"spec": "ZF LifeguardFluid 5, 9 л"}},
                         "Охлаждение": {"Антифриз": {"spec": "G48 (синий), 11 л"}}}},

    # -------------------------------------------------- MERCEDES
    {"key": "mercedes_w211_e200_m271_at", "make": "Mercedes-Benz", "model": "E-Class", "generation": "W211 (2002–2009)",
     "year_from": 2002, "year_to": 2009, "engine": "1.8 Kompressor", "engine_code": "M271",
     "fuel_type": "petrol", "transmission": "AT", "config_label": "E200K (M271), АКПП",
     "common_issues": ["Растяжение цепи ГРМ.", "Течи масла.", "Износ балансирных валов."],
     "parts_overrides": {"Двигатель": {"Цепь ГРМ": {"oem": "INA 553 0186 10"}, "Моторное масло": {"spec": "5W-40, 5.5 л"}},
                         "Трансмиссия": {"ATF (масло АКПП)": {"spec": "MB 236.14, 9 л"}},
                         "Охлаждение": {"Антифриз": {"spec": "MB 325.0, 8.5 л"}}}},

    {"key": "mercedes_w204_c200_m271_at", "make": "Mercedes-Benz", "model": "C-Class", "generation": "W204 (2007–2014)",
     "year_from": 2007, "year_to": 2014, "engine": "1.8 CGI", "engine_code": "M271 Evo",
     "fuel_type": "petrol", "transmission": "AT", "config_label": "C200 CGI (M271 Evo), АКПП",
     "common_issues": ["Проблемы с цепью ГРМ.", "Загрязнение клапанов (GDI)."],
     "parts_overrides": {"Двигатель": {"Цепь ГРМ": {"oem": "INA 553 0186 10"}, "Моторное масло": {"spec": "5W-30, 5.5 л"}},
                         "Охлаждение": {"Антифриз": {"spec": "MB 325.6, 9 л"}}}},

    # -------------------------------------------------- AUDI
    {"key": "audi_a4_b8_20_cdn_at", "make": "Audi", "model": "A4", "generation": "B8 (2007–2015)",
     "year_from": 2007, "year_to": 2015, "engine": "2.0 TFSI бензин", "engine_code": "CDN",
     "fuel_type": "petrol", "transmission": "AT", "config_label": "2.0 TFSI (CDN), АКПП",
     "common_issues": ["Расход масла (поршневые кольца).", "Растяжение цепи ГРМ.", "Износ поршней."],
     "parts_overrides": {"Двигатель": {"Цепь ГРМ": {"oem": "INA 553 0186 10"}, "Моторное масло": {"spec": "5W-40, 4.6 л"}},
                         "Трансмиссия": {"ATF (масло АКПП)": {"spec": "ZF LifeguardFluid 8, 8 л"}},
                         "Охлаждение": {"Антифриз": {"spec": "G13, 8 л"}}}},

    {"key": "audi_a3_8p_16_bse_mt", "make": "Audi", "model": "A3", "generation": "8P (2003–2013)",
     "year_from": 2003, "year_to": 2013, "engine": "1.6 бензин", "engine_code": "BSE",
     "fuel_type": "petrol", "transmission": "MT", "config_label": "1.6 (BSE), МКПП",
     "common_issues": ["Износ катушек зажигания.", "Загрязнение дросселя."],
     "parts_overrides": {"Двигатель": {"Ремень ГРМ": {"oem": "ContiTech CT1077"}, "Моторное масло": {"spec": "5W-30, 4.3 л"}},
                         "Охлаждение": {"Антифриз": {"spec": "G12++, 7 л"}}}},

    # -------------------------------------------------- VW
    {"key": "vw_tiguan_5n_20_caw_at", "make": "Volkswagen", "model": "Tiguan", "generation": "5N (2007–2016)",
     "year_from": 2007, "year_to": 2016, "engine": "2.0 TSI бензин", "engine_code": "CAW",
     "fuel_type": "petrol", "transmission": "AT", "config_label": "2.0 TSI (CAW), АКПП",
     "common_issues": ["Расход масла, растяжение цепи ГРМ.", "Проблемы с DSG."],
     "parts_overrides": {"Двигатель": {"Цепь ГРМ": {"oem": "INA 553 0186 10"}, "Моторное масло": {"spec": "5W-40, 5 л"}},
                         "Трансмиссия": {"ATF (масло АКПП)": {"spec": "DSG DQ250, 6 л"}},
                         "Охлаждение": {"Антифриз": {"spec": "G12++, 8 л"}}}},

    {"key": "vw_polo_6r_16_cfna_mt", "make": "Volkswagen", "model": "Polo", "generation": "6R (2009–2017)",
     "year_from": 2009, "year_to": 2017, "engine": "1.6 бензин", "engine_code": "CFNA",
     "fuel_type": "petrol", "transmission": "MT", "config_label": "1.6 (CFNA), МКПП",
     "common_issues": ["Расход масла, износ катушек.", "Пластиковые фланцы ОЖ."],
     "parts_overrides": {"Двигатель": {"Ремень ГРМ": {"oem": "ContiTech CT1077"}, "Моторное масло": {"spec": "5W-40, 4 л"}},
                         "Охлаждение": {"Антифриз": {"spec": "G12++, 5 л"}}}},

    # -------------------------------------------------- RENAULT
    {"key": "renault_logan_1_16_k7m_mt", "make": "Renault", "model": "Logan", "generation": "I (2004–2012)",
     "year_from": 2004, "year_to": 2012, "engine": "1.6 бензин", "engine_code": "K7M",
     "fuel_type": "petrol", "transmission": "MT", "config_label": "1.6 (K7M), МКПП",
     "common_issues": ["Течи масла по прокладкам.", "Износ катушки зажигания."],
     "parts_overrides": {"Двигатель": {"Ремень ГРМ": {"oem": "Gates 5678XS"}, "Моторное масло": {"spec": "5W-40, 3.8 л"}},
                         "Охлаждение": {"Антифриз": {"spec": "Renault Glaceol RX, 5.5 л"}}}},

    {"key": "renault_duster_1_16_k4m_mt", "make": "Renault", "model": "Duster", "generation": "I (2010–2017)",
     "year_from": 2010, "year_to": 2017, "engine": "1.6 бензин", "engine_code": "K4M",
     "fuel_type": "petrol", "transmission": "MT", "config_label": "1.6 (K4M), МКПП",
     "common_issues": ["Износ цепи ГРМ.", "Течи масла."],
     "parts_overrides": {"Двигатель": {"Ремень ГРМ": {"oem": "Gates 5678XS"}, "Моторное масло": {"spec": "5W-40, 4.5 л"}},
                         "Охлаждение": {"Антифриз": {"spec": "Renault Glaceol RX, 6 л"}}}},

    # -------------------------------------------------- SKODA
    {"key": "skoda_octavia_a5_16_bse_mt", "make": "Skoda", "model": "Octavia", "generation": "A5 (2004–2013)",
     "year_from": 2004, "year_to": 2013, "engine": "1.6 MPI бензин", "engine_code": "BSE",
     "fuel_type": "petrol", "transmission": "MT", "config_label": "1.6 MPI (BSE), МКПП",
     "common_issues": ["Износ катушек зажигания.", "Пластиковые фланцы ОЖ."],
     "parts_overrides": {"Двигатель": {"Ремень ГРМ": {"oem": "ContiTech CT1077"}, "Моторное масло": {"spec": "5W-40, 4.3 л"}},
                         "Охлаждение": {"Антифриз": {"spec": "G12++, 7 л"}}}},

    # -------------------------------------------------- FORD
    {"key": "ford_focus_2_18_duratec_mt", "make": "Ford", "model": "Focus", "generation": "II (2004–2011)",
     "year_from": 2004, "year_to": 2011, "engine": "1.8 Duratec", "engine_code": "QQDB",
     "fuel_type": "petrol", "transmission": "MT", "config_label": "1.8 Duratec, МКПП",
     "common_issues": ["Износ катушки зажигания.", "Течи масла."],
     "parts_overrides": {"Двигатель": {"Ремень ГРМ": {"oem": "Gates 5498XS"}, "Моторное масло": {"spec": "5W-30, 4.3 л"}},
                         "Охлаждение": {"Антифриз": {"spec": "Ford Super Plus, 6.5 л"}}}},

    {"key": "ford_mondeo_4_20_duratec_at", "make": "Ford", "model": "Mondeo", "generation": "IV (2007–2014)",
     "year_from": 2007, "year_to": 2014, "engine": "2.0 Duratec", "engine_code": "AOBA",
     "fuel_type": "petrol", "transmission": "AT", "config_label": "2.0 Duratec (AOBA), АКПП",
     "common_issues": ["Расход масла.", "Износ катушек зажигания."],
     "parts_overrides": {"Двигатель": {"Цепь ГРМ": {"oem": "Ford 1725059"}, "Моторное масло": {"spec": "5W-30, 4.3 л"}},
                         "Трансмиссия": {"ATF (масло АКПП)": {"spec": "Ford Mercon V, 7 л"}},
                         "Охлаждение": {"Антифриз": {"spec": "Ford Super Plus, 7 л"}}}},

    # -------------------------------------------------- OPEL
    {"key": "opel_astra_h_18_z18xer_mt", "make": "Opel", "model": "Astra", "generation": "H (2004–2014)",
     "year_from": 2004, "year_to": 2014, "engine": "1.8 бензин", "engine_code": "Z18XER",
     "fuel_type": "petrol", "transmission": "MT", "config_label": "1.8 (Z18XER), МКПП",
     "common_issues": ["Проблемы с цепью ГРМ.", "Износ катушки зажигания."],
     "parts_overrides": {"Двигатель": {"Цепь ГРМ": {"oem": "INA 553 0186 10"}, "Моторное масло": {"spec": "5W-30, 4.5 л"}},
                         "Охлаждение": {"Антифриз": {"spec": "GM DexCool, 6.5 л"}}}},

    # -------------------------------------------------- LADA
    {"key": "lada_vesta_16_21129_mt", "make": "Lada", "model": "Vesta", "generation": "I (2015–2022)",
     "year_from": 2015, "year_to": 2022, "engine": "1.6 бензин", "engine_code": "21129",
     "fuel_type": "petrol", "transmission": "MT", "config_label": "1.6 (21129), МКПП",
     "common_issues": ["Шум в КПП (подшипники).", "Износ опор двигателя."],
     "parts_overrides": {"Двигатель": {"Ремень ГРМ": {"oem": "Gates 5678XS"}, "Моторное масло": {"spec": "5W-40, 4.4 л"}},
                         "Охлаждение": {"Антифриз": {"spec": "Coolstream A-40, 7.8 л"}}}},

    {"key": "lada_granta_16_11186_mt", "make": "Lada", "model": "Granta", "generation": "I (2011–2018)",
     "year_from": 2011, "year_to": 2018, "engine": "1.6 бензин", "engine_code": "11186",
     "fuel_type": "petrol", "transmission": "MT", "config_label": "1.6 (11186), МКПП",
     "common_issues": ["Шум КПП.", "Износ катушки зажигания."],
     "parts_overrides": {"Двигатель": {"Ремень ГРМ": {"oem": "Gates 5678XS"}, "Моторное масло": {"spec": "5W-40, 3.5 л"}},
                         "Охлаждение": {"Антифриз": {"spec": "Coolstream A-40, 7.8 л"}}}},
]


# ===================== ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ =====================
def _applicable(cond, vehicle):
    for attr, allowed in cond.items():
        if vehicle.get(attr) not in allowed:
            return False
    return True


def build_parts(vehicle):
    """Собирает полный список деталей: шаблон + overrides конкретного авто."""
    parts = []
    overrides = vehicle.get("parts_overrides", {})
    for cat, entries in PARTS_TEMPLATE.items():
        cat_ov = overrides.get(cat, {})
        for entry in entries:
            if "applicable" in entry and not _applicable(entry["applicable"], vehicle):
                continue
            name = entry["name"]
            ov = cat_ov.get(name, {})
            parts.append({
                "category": cat,
                "name": name,
                "oem": ov.get("oem", "—"),
                "spec": ov.get("spec", entry.get("spec", "")),
                "interval_km": ov.get("interval_km", entry.get("interval_km")),
            })
    return parts


def get_vehicle(key):
    return next((v for v in VEHICLES if v["key"] == key), None)


def catalog_tree():
    """Иерархия: марка → модель → поколение → двигатель → [ключи конфигов]."""
    tree = {}
    for v in VEHICLES:
        make, model, gen = v["make"], v["model"], v["generation"]
        eng = f"{v['engine']} ({v['engine_code']})"
        tree.setdefault(make, {}).setdefault(model, {}).setdefault(gen, {}).setdefault(eng, []).append(v["key"])
    return tree


def all_engines():
    """Все уникальные двигатели из каталога (для свапа)."""
    seen = {}
    for v in VEHICLES:
        label = f"{v['engine']} ({v['engine_code']}) — {v['make']} {v['model']}"
        if label not in seen:
            seen[label] = {"engine": v["engine"], "engine_code": v["engine_code"],
                           "fuel_type": v["fuel_type"]}
    return seen


def get_engine_by_label(label):
    """Возвращает словарь {engine, engine_code, fuel_type} по метке из all_engines()."""
    engines = all_engines()
    return engines.get(label)


def all_transmissions():
    """Уникальные типы КПП для свапа."""
    return {"MT": "МКПП", "AT": "АКПП", "CVT": "Вариатор", "DCT": "Робот (DCT)"}