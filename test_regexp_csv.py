from pylint.config.argument import _regexp_csv_transfomer

test_input = "(foo{1,3}),(bar)"
result = _regexp_csv_transfomer(test_input)
print(f"Input: {test_input}")
print(f"Number of patterns: {len(result)}")
print("Patterns:")
for pattern in result:
    print(f"  {pattern.pattern}")
