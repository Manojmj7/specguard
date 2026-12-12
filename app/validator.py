def validate_attendee_count(attendee_count: object) -> tuple[bool, str]:
    if type(attendee_count) is not int:
        return (False, "attendee_count must be an exact integer (booleans, floats, strings, and None are not allowed)")
    if attendee_count < 1 or attendee_count > 100:
        return (False, "attendee_count must be between 1 and 100 inclusive")
    return (True, "valid")