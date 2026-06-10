from datetime import datetime
from typing import Dict, List, Optional

class GymCourseTool:
    def __init__(self):
        # Database simulato dei corsi della palestra
        self.courses = {
            "crossfit": {
                "name": "Crossfit",
                "description": "Allenamento ad alta intensità incentrato su forza e condizionamento metabolico.",
                "duration": "50 minuti",
                "intensity": "Alta"
            },
            "yoga_vinyasa": {
                "name": "Yoga Vinyasa",
                "description": "Flusso dinamico di posizioni coordinate con il respiro per flessibilità e rilassamento.",
                "duration": "60 minuti",
                "intensity": "Media-Bassa"
            },
            "spinning": {
                "name": "Spinning",
                "description": "Allenamento cardio ad alta intensità su bike stazionaria a ritmo di musica.",
                "duration": "45 minuti",
                "intensity": "Alta"
            },
            "pilates": {
                "name": "Pilates Matwork",
                "description": "Esercizi posturali focalizzati sul rinforzo del core e della colonna vertebrale.",
                "duration": "55 minuti",
                "intensity": "Media"
            }
        }

    def get_info(self, course_name: str) -> str:
        key = course_name.lower().replace(" ", "_")
        course = self.courses.get(key)
        if not course:
            return f"Corso non trovato. Ecco i corsi disponibili: {list(self.courses.keys())}"
        
        return (f"Corso: {course['name']}\n"
                f"Descrizione: {course['description']}\n"
                f"Durata della sessione: {course['duration']}\n"
                f"Livello Intensità: {course['intensity']}")


class GymScheduleTool:
    def __init__(self):
        # Database simulato del calendario settimanale delle lezioni
        self.classes = [
            {"course_name": "Crossfit", "date": "2026-06-15", "time": "13:00", "spots_available": 5, "trainer": "Coach Marco"},
            {"course_name": "Crossfit", "date": "2026-06-15", "time": "19:00", "spots_available": 2, "trainer": "Coach Marco"},
            {"course_name": "Yoga Vinyasa", "date": "2026-06-16", "time": "09:00", "spots_available": 12, "trainer": "Sara (Yogi)"},
            {"course_name": "Spinning", "date": "2026-06-16", "time": "18:30", "spots_available": 0, "trainer": "Davide B."},
            {"course_name": "Pilates Matwork", "date": "2026-06-17", "time": "10:00", "spots_available": 8, "trainer": "Sara (Yogi)"}
        ]

    def get_classes(self, course_name: Optional[str] = None, start_date: Optional[str] = None) -> str:
        filtered_classes = self.classes
        if course_name:
            filtered_classes = [c for c in filtered_classes if c["course_name"].lower() == course_name.lower()]
        if start_date:
            filtered_classes = [c for c in filtered_classes if c["date"] >= start_date]
        
        if not filtered_classes:
            return "Nessuna lezione trovata per i criteri cercati."
        
        result = "Lezioni pianificate trovate:\n"
        for c in filtered_classes:
            result += (f"- {c['course_name']} il {c['date']} alle {c['time']} con {c['trainer']} "
                       f"({c['spots_available']} posti rimasti)\n")
        return result


class TrainerBookingTool:
    def __init__(self):
        # Database simulato degli slot liberi per consulenze/personal training personalizzati
        self.available_slots = [
            {"trainer_id": "PT01", "trainer_name": "Coach Marco", "date": "2026-06-11", "time": "11:00"},
            {"trainer_id": "PT01", "trainer_name": "Coach Marco", "date": "2026-06-11", "time": "15:00"},
            {"trainer_id": "PT02", "trainer_name": "Sara (Yogi)", "date": "2026-06-12", "time": "10:30"},
            {"trainer_id": "PT03", "trainer_name": "Davide B.", "date": "2026-06-12", "time": "16:00"}
        ]

    def book_session(self, date: str, time: str, trainer_id: Optional[str] = None) -> str:
        available = [slot for slot in self.available_slots if slot["date"] == date and slot["time"] == time]
        
        if trainer_id:
            available = [slot for slot in available if slot["trainer_id"] == trainer_id]
        
        if not available:
            return f"Nessuno slot disponibile per data/ora inseriti. Ecco i prossimi liberi: {self.available_slots}"
        
        slot = available[0]
        return f"Prenotazione confermata con il Personal Trainer {slot['trainer_name']} per il {slot['date']} alle {slot['time']}."