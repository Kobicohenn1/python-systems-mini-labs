"""
Exercise 1: Object-Oriented Programming
Basic classes with constructors, repr, and str methods.
"""

from typing import Dict, Any


class Time:
    """Time class with hour and minute attributes."""
    
    def __init__(self, hour: int, min: int) -> None:
        """Initialize Time with hour and minute."""
        self.hour = hour
        self.min = min
    
    def __repr__(self) -> str:
        """Return string representation for debugging."""
        return f"Time({int(self.hour)},{int(self.min)})"
    
    def __str__(self) -> str:
        """Return formatted time string."""
        return f"{self.hour:02d}:{self.min:02d}"


class Event:
    """Event class with time and event description."""
    
    def __init__(self, time: Time, event: str) -> None:
        """Initialize Event with time and description."""
        self.time = time
        self.event = event
    
    def __repr__(self) -> str:
        """Return string representation for debugging."""
        return f"Event({repr(self.time)},'{self.event}')"
    
    def __str__(self) -> str:
        """Return formatted event string."""
        return f"{str(self.time)}-{self.event}"


class MedicalRecord:
    """Medical record class with patient data and events."""
    
    def __init__(self, name: str, id: int) -> None:
        """Initialize MedicalRecord with name and ID."""
        self.name = name
        self.id = id
        self.data: Dict[str, Event] = {}  # Fixed: instance field instead of class field
    
    def __repr__(self) -> str:
        """Return string representation for debugging."""
        return f'MedicalRecord("{self.name}",{self.id},{self.data})'  # Fixed: return string instead of print
    
    def add(self, time: str, event: str) -> None:
        """Add an event to the medical record."""
        self.data[time] = Event(Time(*tuple(time.split(":"))), event)
    
    def view(self) -> None:
        """Print the medical record information."""
        print("name:", self.name)
        print("ID:", self.id)
        for key, value in sorted(self.data.items()):
            print(key, "-", value.event)
