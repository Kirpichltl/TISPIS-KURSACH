# models.py
from dataclasses import dataclass, field
from typing import List, Optional
import uuid


QUALITY_LABELS = {"budget": "Бюджет", "normal": "Норм", "premium": "Премиум", "factory": "Завод"}


@dataclass
class ReplacementRecord:
    date: str = ""
    mileage_at_replacement: Optional[int] = None
    quality: str = "normal"
    spec: str = ""
    description: str = ""
    is_factory: bool = False

    def to_dict(self):
        return {"date": self.date, "mileage_at_replacement": self.mileage_at_replacement,
                "quality": self.quality, "spec": self.spec,
                "description": self.description, "is_factory": self.is_factory}

    @classmethod
    def from_dict(cls, d):
        return cls(date=d.get("date", ""),
                   mileage_at_replacement=d.get("mileage_at_replacement"),
                   quality=d.get("quality", "normal"),
                   spec=d.get("spec", ""),
                   description=d.get("description", ""),
                   is_factory=d.get("is_factory", False))


@dataclass
class Part:
    category: str = ""
    name: str = ""
    factory_oem: str = ""
    factory_spec: str = ""
    current_spec: str = ""
    interval_km: Optional[int] = None
    replacements: List[ReplacementRecord] = field(default_factory=list)

    def effective_spec(self):
        return self.current_spec or self.factory_spec

    def is_modified(self):
        return bool(self.current_spec) and self.current_spec != self.factory_spec

    def last_replacement(self):
        """Возвращает последнюю не-заводскую замену (или None)."""
        non_factory = [r for r in self.replacements if not r.is_factory]
        return non_factory[-1] if non_factory else None

    def to_dict(self):
        return {"category": self.category, "name": self.name,
                "factory_oem": self.factory_oem, "factory_spec": self.factory_spec,
                "current_spec": self.current_spec, "interval_km": self.interval_km,
                "replacements": [r.to_dict() for r in self.replacements]}

    @classmethod
    def from_dict(cls, d):
        return cls(category=d.get("category", ""), name=d.get("name", ""),
                   factory_oem=d.get("factory_oem", ""), factory_spec=d.get("factory_spec", ""),
                   current_spec=d.get("current_spec", ""), interval_km=d.get("interval_km"),
                   replacements=[ReplacementRecord.from_dict(r) for r in d.get("replacements", [])])


@dataclass
class CarProfile:
    id: str = ""
    name: str = ""
    make: str = ""
    model: str = ""
    year: int = 2015
    fuel_type: str = "petrol"
    transmission: str = "MT"
    engine_volume: float = 1.6
    mileage: int = 100000
    catalog_key: str = ""
    config_label: str = ""
    engine_code: str = ""
    engine_name: str = ""
    original_engine_code: str = ""
    original_engine_name: str = ""
    swap_engine_code: str = ""
    swap_engine_name: str = ""
    common_issues: List[str] = field(default_factory=list)
    parts: List[Part] = field(default_factory=list)

    def __post_init__(self):
        if not self.id:
            self.id = str(uuid.uuid4())[:8]

    def is_swapped(self):
        return bool(self.swap_engine_code) or (
            bool(self.original_engine_code) and self.original_engine_code != self.engine_code
        )

    def title(self):
        base = f"{self.make} {self.model} ({self.year})" if self.make or self.model else (self.name or "Без названия")
        if self.engine_code:
            base += f" • {self.engine_code}"
        if self.config_label:
            base += f" • {self.config_label}"
        return base

    def parts_replaced_within(self, keywords, mileage_window=30000):
        for part in self.parts:
            if not any(k.lower() in part.name.lower() for k in keywords):
                continue
            last = part.last_replacement()
            if not last or last.mileage_at_replacement is None:
                continue
            km_since = self.mileage - last.mileage_at_replacement
            if 0 <= km_since <= mileage_window:
                q = (last.quality or "normal").lower()
                if q == "premium":
                    return 0.25
                elif q == "budget":
                    return 0.6
                else:
                    return 0.4
        return 1.0

    def to_dict(self):
        return {"id": self.id, "name": self.name, "make": self.make, "model": self.model,
                "year": self.year, "fuel_type": self.fuel_type, "transmission": self.transmission,
                "engine_volume": self.engine_volume, "mileage": self.mileage,
                "catalog_key": self.catalog_key, "config_label": self.config_label,
                "engine_code": self.engine_code, "engine_name": self.engine_name,
                "original_engine_code": self.original_engine_code,
                "original_engine_name": self.original_engine_name,
                "swap_engine_code": self.swap_engine_code,
                "swap_engine_name": self.swap_engine_name,
                "common_issues": self.common_issues,
                "parts": [p.to_dict() for p in self.parts]}

    @classmethod
    def from_dict(cls, d):
        return cls(id=d.get("id", ""), name=d.get("name", ""), make=d.get("make", ""),
                   model=d.get("model", ""), year=d.get("year", 2015),
                   fuel_type=d.get("fuel_type", "petrol"), transmission=d.get("transmission", "MT"),
                   engine_volume=d.get("engine_volume", 1.6), mileage=d.get("mileage", 100000),
                   catalog_key=d.get("catalog_key", ""), config_label=d.get("config_label", ""),
                   engine_code=d.get("engine_code", ""), engine_name=d.get("engine_name", ""),
                   original_engine_code=d.get("original_engine_code", ""),
                   original_engine_name=d.get("original_engine_name", ""),
                   swap_engine_code=d.get("swap_engine_code", ""),
                   swap_engine_name=d.get("swap_engine_name", ""),
                   common_issues=d.get("common_issues", []),
                   parts=[Part.from_dict(p) for p in d.get("parts", [])])


def default_profile():
    return CarProfile(name="Быстрая диагностика", mileage=100000)


def profile_from_catalog(vehicle_key, profile_name, mileage, year,
                         swap_engine=None, swap_transmission=None):
    """
    Создаёт профиль по выбранной конфигурации из каталога.
    - swap_engine: dict {engine, engine_code, fuel_type} или None
    - swap_transmission: str ("MT","AT","CVT","DCT") или None
    - Все детали получают заводскую замену по умолчанию.
    """
    from car_catalog import get_vehicle, build_parts
    v = get_vehicle(vehicle_key)
    if not v:
        raise ValueError(f"Конфигурация '{vehicle_key}' не найдена в каталоге")

    # --- детали из шаблона + overrides ---
    parts = []
    for p in build_parts(v):
        parts.append(Part(
            category=p["category"], name=p["name"],
            factory_oem=p["oem"], factory_spec=p["spec"],
            interval_km=p["interval_km"],
            replacements=[ReplacementRecord(
                date=str(year), mileage_at_replacement=0,
                quality="factory", spec=p["spec"],
                description="Установлено на заводе", is_factory=True,
            )],
        ))

    # --- определяем двигатель (свап?) ---
    final_engine_code = v["engine_code"]
    final_engine_name = v["engine"]
    final_fuel = v["fuel_type"]
    swap_code = ""
    swap_name = ""
    if swap_engine:
        swap_code = swap_engine.get("engine_code", "")
        swap_name = swap_engine.get("engine", "")
        final_engine_code = swap_code
        final_engine_name = swap_name
        final_fuel = swap_engine.get("fuel_type", final_fuel)

    # --- коробка ---
    final_trans = swap_transmission or v["transmission"]

    # --- объём (из строки engine) ---
    try:
        volume = float(v["engine"].split()[0].replace(",", "."))
    except (ValueError, IndexError):
        volume = 1.6

    return CarProfile(
        name=profile_name or f"{v['make']} {v['model']}",
        make=v["make"], model=v["model"], year=year,
        fuel_type=final_fuel, transmission=final_trans,
        engine_volume=volume, mileage=mileage,
        catalog_key=vehicle_key, config_label=v["config_label"],
        engine_code=final_engine_code, engine_name=final_engine_name,
        original_engine_code=v["engine_code"], original_engine_name=v["engine"],
        swap_engine_code=swap_code, swap_engine_name=swap_name,
        common_issues=list(v["common_issues"]),
        parts=parts,
    )