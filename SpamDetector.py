** start of main.py **

def is_spam(number):
    # Remove all symbols except digits and '+'
    clean = ""
    for ch in number:
        if ch.isdigit() or ch == '+':
            clean += ch

    # Example: "+0123456789012"
    # We must extract country, area, ccc, dddd from the original format
    # Format: +A (BBB) CCC-DDDD

    # Step 1: find country code
    plus_index = number.find('+')
    space_index = number.find(' ')
    country = number[plus_index + 1:space_index]

    # Step 2: area code
    start_area = number.find('(') + 1
    end_area = number.find(')')
    area = number[start_area:end_area]

    # Step 3: local number parts
    space_after_area = number.find(')') + 2
    dash_index = number.find('-')
    ccc = number[space_after_area:dash_index]
    dddd = number[dash_index + 1:]

    # ---- Rule 1: Country code ----
    if len(country) > 2 or not country.startswith('0'):
        return True  # spam

    # ---- Rule 2: Area code ----
    area_val = int(area)
    if area_val > 900 or area_val < 200:
        return True  # spam

    # ---- Rule 3: Local number sum ----
    sum_local = int(ccc[0]) + int(ccc[1]) + int(ccc[2])
    if str(sum_local) in dddd:
        return True  # spam

    # ---- Rule 4: Four same digits in a row ----
    digits_only = ""
    for ch in number:
        if ch.isdigit():
            digits_only += ch

    count = 1
    for i in range(1, len(digits_only)):
        if digits_only[i] == digits_only[i - 1]:
            count += 1
            if count >= 4:
                return True  # spam
        else:
            count = 1

    # If none of the rules are true
    return False


** end of main.py **

