import json
import os
from models import CarProfile

PROFILES_FILE = os.path.join(os.path.dirname(__file__), "profiles.json")


class ProfileManager:
    def __init__(self):
        self.profiles = []
        self._load()

    def _load(self):
        if not os.path.exists(PROFILES_FILE):
            return
        try:
            with open(PROFILES_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            self.profiles = [CarProfile.from_dict(d) for d in data]
        except Exception:
            self.profiles = []

    def save(self):
        with open(PROFILES_FILE, "w", encoding="utf-8") as f:
            json.dump([p.to_dict() for p in self.profiles], f, ensure_ascii=False, indent=2)

    def add(self, profile):
        self.profiles.append(profile)
        self.save()

    def update(self, profile):
        for i, p in enumerate(self.profiles):
            if p.id == profile.id:
                self.profiles[i] = profile
                break
        self.save()

    def delete(self, profile_id):
        self.profiles = [p for p in self.profiles if p.id != profile_id]
        self.save()

    def get(self, profile_id):
        return next((p for p in self.profiles if p.id == profile_id), None)