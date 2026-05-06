[tool.pylint.basic]
bad-names-rgxs = "(foo{1,3})"
def _regexp_csv_transfomer(value: str) -> Sequence[Pattern[str]]:
    """Transforms a comma separated list of regular expressions."""
    patterns: list[Pattern[str]] = []
    in_curly = 0
    current_pattern = ""
    for char in value:
        if char == '{':
            in_curly += 1
        elif char == '}':
            in_curly -= 1
        
        if char == ',' and in_curly == 0:
            if current_pattern:
                patterns.append(_regex_transformer(current_pattern.strip()))
                current_pattern = ""
        else:
            current_pattern += char
    
    if current_pattern:
        patterns.append(_regex_transformer(current_pattern.strip()))
    
    return patterns
def _regexp_csv_transfomer(value: str) -> Sequence[Pattern[str]]:
    """Transforms a comma separated list of regular expressions."""
    patterns: list[Pattern[str]] = []
    in_curly = 0
    current_pattern = ""
    for char in value:
        if char == '{':
            in_curly += 1
        elif char == '}':
            in_curly -= 1
        
        if char == ',' and in_curly == 0:
            if current_pattern:
                patterns.append(_regex_transformer(current_pattern.strip()))
                current_pattern = ""
        else:
            current_pattern += char
    
    if current_pattern:
        patterns.append(_regex_transformer(current_pattern.strip()))
    
    return patterns
def _regexp_csv_transfomer(value: str) -> Sequence[Pattern[str]]:
    """Transforms a comma separated list of regular expressions."""
    patterns: list[Pattern[str]] = []
    in_curly = 0
    current_pattern = ""
    for char in value:
        if char == '{':
            in_curly += 1
        elif char == '}':
            in_curly -= 1
        
        if char == ',' and in_curly == 0:
            if current_pattern:
                patterns.append(_regex_transformer(current_pattern.strip()))
                current_pattern = ""
        else:
            current_pattern += char
    
    if current_pattern:
        patterns.append(_regex_transformer(current_pattern.strip()))
    
    return patterns
