"""
Exercise 2: Metaclass System
Custom class creation system using dictionaries and functions.
"""

from typing import Dict, Any, Callable, Optional


def make_class(attrs: Dict[str, Any], base: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """
    Create a class-like object using dictionaries.
    
    Args:
        attrs: Dictionary of class attributes and methods
        base: Optional base class dictionary
        
    Returns:
        Dictionary representing the class
    """
    def get(name: str) -> Any:
        """Get attribute from attrs or base class."""
        if name in attrs:
            return attrs[name]
        elif base:
            return base['get'](name)
    
    def set(name: str, val: Any) -> None:
        """Set attribute in attrs."""
        attrs[name] = val
    
    def new(*args: Any) -> Dict[str, Any]:
        """Create new instance."""
        instance_attrs: Dict[str, Any] = {}
        
        def get(name: str) -> Any:
            """Get attribute from instance or class."""
            if name in instance_attrs:
                return instance_attrs[name]
            else:
                val = cls['get'](name)
                if callable(val):
                    return lambda *args: val(obj, *args)
                else:
                    return val
        
        def set(name: str, val: Any) -> None:
            """Set attribute in instance."""
            instance_attrs[name] = val
        
        obj = {'get': get, 'set': set}
        init = get('__init__')
        if init:
            init(*args)
        return obj
    
    cls = {'get': get, 'set': set, 'new': new}
    return cls


def make_time_class() -> Dict[str, Any]:
    """Create Time class using make_class."""
    def __init__(self: Dict[str, Any], hour: int, min: int) -> None:
        """Initialize Time instance."""
        self['set']('hours', hour)
        self['set']('minutes', min)
    
    def __str__(self: Dict[str, Any]) -> str:
        """String representation of Time."""
        return f"'{int(self['get']('hours')):02d}:{int(self['get']('minutes')):02d}'"
    
    return make_class(locals())


def make_event_class() -> Dict[str, Any]:
    """Create Event class using make_class."""
    def __init__(self: Dict[str, Any], time: Dict[str, Any], event: str) -> None:
        """Initialize Event instance."""
        self['set']('time', time)
        self['set']('event', event)
    
    def __str__(self: Dict[str, Any]) -> str:
        """String representation of Event."""
        return f"{self['get']('time')['get']('__str__')()}-{str(self['get']('event'))}"
    
    return make_class(locals())


def make_medical_record() -> Dict[str, Any]:
    """Create MedicalRecord class using make_class."""
    def __init__(self: Dict[str, Any], name: str, id: int) -> None:
        """Initialize MedicalRecord instance."""
        self['set']('name', name)
        self['set']('id', id)
        self['set']('data', {})
    
    def add(self: Dict[str, Any], time: str, event: str) -> None:
        """Add event to medical record."""
        self['get']('data')[time] = make_event_class()['new'](
            make_time_class()['new'](*tuple(time.split(":"))), event
        )
    
    def view(self: Dict[str, Any]) -> None:
        """View medical record data."""
        print("name:", str(self['get']('name')))
        print("ID:", str(self['get']('id')))
        for key, val in sorted(self['get']('data').items()):
            print(key, "-", val['get']('event'))
    
    return make_class(locals())


# Create class instances
TimeClass = make_time_class()
EventClass = make_event_class()
MedicalRecordClass = make_medical_record()

