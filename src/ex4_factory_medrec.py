"""
Exercise 4: Factory Pattern and Medical Record System
Advanced class creation with inheritance and medical record validation.
"""

from typing import Dict, Any, Optional, Callable


def make_class2(holder: str, attrs: Dict[str, Any], base: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """
    Enhanced class creation with info method and inheritance.
    
    Args:
        holder: Class name
        attrs: Class attributes and methods
        base: Optional base class
        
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
    
    def info() -> None:
        """Print class information."""
        if base:
            base['info']()
        print("class:", holder)
        print("methods:")
        for key, val in attrs.items():
            if callable(val):
                print(key)
        print("attributes:")
        for key, val in attrs.items():
            if not callable(val):
                print(key, ":", val)
    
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
        
        def info() -> None:
            """Print instance information."""
            cls['info']()
            for key, val in instance_attrs.items():
                if not callable(val):
                    print(key, ":", val)
        
        def set(name: str, val: Any) -> None:
            """Set attribute in instance."""
            instance_attrs[name] = val
        
        obj = {'get': get, 'set': set, 'info': info}
        init = get('__init__')
        if init:
            init(*args)
        return obj
    
    cls = {'get': get, 'set': set, 'new': new, 'info': info}
    cls['set']('name', holder)
    return cls


def make_account_class() -> Dict[str, Any]:
    """Create Account class using make_class2."""
    def __init__(self: Dict[str, Any], owner: str, ID: int) -> None:
        """Initialize Account instance."""
        self['set']('owner', owner)
        self['set']('ID', ID)
    
    return make_class2('Account', {'__init__': __init__, 'interest': 0.05})


def make_saving_account_class() -> Dict[str, Any]:
    """Create SavingAccount class with inheritance."""
    interest = 0.075
    type_acc = 'saving'
    
    def strAccount(self: Dict[str, Any]) -> str:
        """String representation of SavingAccount."""
        s = self['get']('name') + '(owner:' + self['get']('owner') + ',ID:' + str(self['get']('ID'))
        return s + ',interest:' + str(self['get']('interest')) + ')'
    
    return make_class2('SaveAccount', locals(), base=Account)


# Create class instances
Account = make_account_class()
SaveAccount = make_saving_account_class()


def make_medical_record(name: str, data: int) -> Dict[str, Any]:
    """
    Create medical record with validation.
    
    Args:
        name: Patient name
        data: Patient ID
        
    Returns:
        Dictionary with medical record methods
    """
    try:
        if not isinstance(name, str) or not isinstance(data, int):
            raise TypeError("<class 'TypeError'> :invalid parameters type")
    except TypeError as e:
        print(e)
        print("ID:", type(data))
        print("name:", type(name))
        return {}
    
    save = data
    data = {}
    
    def addData(time: str, activity: str) -> None:
        """Add data to medical record with validation."""
        EventList = ('registration', 'doctor checkup', 'procedure', 'radiography', 'blood test', 'hospital discharge')
        
        # Validate time format
        try:
            if len(time) != 5 or time[2] != ':':
                raise TypeError("<class 'TypeError'> : invalid time format XX:XX")
        except TypeError as e:
            print(e)
            print("time:", time)
            return
        
        # Validate time values
        try:
            hour, minute = time.split(':')
            if int(hour) >= 24 or int(minute) >= 60:
                raise TypeError("<class 'TypeError'> : invalid time value")
        except (ValueError, TypeError) as e:
            print(e)
            print("time", time)
            return
        
        # Check for duplicate registration
        try:
            if activity == 'registration' and 'registration' in data.values():
                raise ValueError("<class 'ValueError'> : this event is present")
        except ValueError as e:
            print(e)
            print("event:", activity)
            return
        
        # Validate activity
        try:
            if activity not in EventList:
                raise ValueError("<class 'ValueError'> : this event not possible")
        except ValueError as e:
            print(e)
            print("event:", activity)
            return
        
        data[time] = activity
    
    def inData(activity: str) -> bool:
        """Check if activity exists in data."""
        return activity in data.values()
    
    def notInData(activity: str) -> bool:
        """Check if activity does not exist in data."""
        return activity not in data.values()
    
    def view(activity: str) -> None:
        """View all times for a specific activity."""
        listActive = sorted([k for k in data if data[k] == activity])
        if len(listActive) > 0:
            print(str(listActive)[1:-1])
        else:
            print("no events")
    
    def printRecord(var: int = 0) -> Dict[str, Any]:
        """Print record and return iterator methods."""
        print('{} {}'.format(name, save))
        
        def next() -> None:
            """Get next event in chronological order."""
            nonlocal var
            items = list(sorted(data.items()))
            try:
                print("'"f'{items[var][0]}-{items[var][1]}'"'")
                var += 1
            except IndexError as e:
                print("<class 'IndexError'> :", e)
        
        def hasMore() -> bool:
            """Check if there are more events."""
            nonlocal var
            return var < len(data)
        
        return {'next': next, 'hasMore': hasMore}
    
    return {
        'addData': addData, 
        'inData': inData, 
        'notInData': notInData, 
        'view': view, 
        'printRecord': printRecord
    }

