"""
Tests for Exercise 1: Object-Oriented Programming
"""

import pytest
from src.ex1_oop import Time, Event, MedicalRecord


class TestTime:
    """Test Time class functionality."""
    
    def test_time_creation(self):
        """Test Time object creation."""
        t = Time(14, 30)
        assert t.hour == 14
        assert t.min == 30
    
    def test_time_str(self):
        """Test Time string representation."""
        t = Time(9, 5)
        assert str(t) == "09:05"
    
    def test_time_repr(self):
        """Test Time repr representation."""
        t = Time(23, 59)
        assert repr(t) == "Time(23,59)"


class TestEvent:
    """Test Event class functionality."""
    
    def test_event_creation(self):
        """Test Event object creation."""
        time = Time(10, 15)
        event = Event(time, "doctor visit")
        assert event.time == time
        assert event.event == "doctor visit"
    
    def test_event_str(self):
        """Test Event string representation."""
        time = Time(10, 15)
        event = Event(time, "doctor visit")
        assert str(event) == "10:15-doctor visit"


class TestMedicalRecord:
    """Test MedicalRecord class functionality."""
    
    def test_medical_record_creation(self):
        """Test MedicalRecord object creation."""
        mr = MedicalRecord("John Doe", 12345)
        assert mr.name == "John Doe"
        assert mr.id == 12345
        assert mr.data == {}
    
    def test_medical_record_add_event(self):
        """Test adding events to medical record."""
        mr = MedicalRecord("Jane Smith", 67890)
        mr.add("14:30", "blood test")
        assert "14:30" in mr.data
        assert mr.data["14:30"].event == "blood test"
    
    def test_medical_record_repr(self):
        """Test MedicalRecord repr representation."""
        mr = MedicalRecord("Test Patient", 11111)
        mr.add("09:00", "registration")
        repr_str = repr(mr)
        assert "MedicalRecord" in repr_str
        assert "Test Patient" in repr_str
        assert "11111" in repr_str

