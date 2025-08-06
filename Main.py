from collections import Counter

def reduce_to_single_digit(n):
    while n > 9 and n not in [11, 22, 33]:
        n = sum(int(d) for d in str(n))
    return n

def calculate_mulank(day):
    return reduce_to_single_digit(day)

def calculate_bhagyank(day, month, year):
    return reduce_to_single_digit(day + month + year)

def calculate_personal_year(day, month, current_year):
    return reduce_to_single_digit(day + month + current_year)

def get_chaldean_number(letter):
    mapping = {
        1: "A I J Q Y",
        2: "B K R",
        3: "C G L S",
        4: "D M T",
        5: "E H N X",
        6: "U V W",
        7: "O Z",
        8: "F P"
    }
    for num, letters in mapping.items():
        if letter.upper() in letters.split():
            return num
    return 0

def calculate_name_number(name):
    total = sum(get_chaldean_number(c) for c in name if c.isalpha())
    return reduce_to_single_digit(total), total

def is_karmic_debt_number(n):
    return n in [13, 14, 16, 19]

def get_number_meaning(n):
    meanings = {
        1: "Leader, independent, ambitious, innovative.",
        2: "Diplomatic, peaceful, sensitive, cooperative.",
        3: "Creative, expressive, social, joyful.",
        4: "Stable, practical, hardworking, disciplined.",
        5: "Adventurous, dynamic, freedom-loving, versatile.",
        6: "Loving, domestic and community-focused.",
        7: "Introspective, spiritual, analytical, mysterious.",
        8: "Ambitious, business-minded, authoritative, powerful.",
        9: "Compassionate, generous, idealistic.",
        11: "Spiritual messenger, intuitive, visionary.",
        22: "Master builder, powerful manifester.",
        33: "Compassionate teacher, healer, guide."
    }
    return meanings.get(n, "Unknown")

def calculate_heart_desire_number(name):
    vowels = 'AEIOUY'
    total = sum(get_chaldean_number(c) for c in name.upper() if c in vowels)
    return reduce_to_single_digit(total) if total else None

def calculate_personality_number(name):
    vowels = 'AEIOUY'
    total = sum(get_chaldean_number(c) for c in name.upper() if c.isalpha() and c not in vowels)
    return reduce_to_single_digit(total) if total else None

def analyze_lo_shu_planes(digits):
    grid = set(digits)
    planes = {
        "Mental": {3, 6, 9},
        "Emotional": {2, 5, 8},
        "Practical": {1, 4, 7},
        "Spiritual": {7, 8, 9},
        "Physical": {1, 2, 3},
        "Creative": {4, 5, 6}
    }
    strong = []
    for name, nums in planes.items():
        if nums.issubset(grid):
            strong.append(name)
    return strong

def repeating_number_analysis(digits, mulank, bhagyank):
    counts = Counter(digits)
    analysis = []
    for i in range(1, 10):
        count = counts.get(i, 0)
        if count == 0:
            analysis.append(f"Digit {i}: 0 time(s) → Absent")
        elif count == 1:
            analysis.append(f"Digit {i}: 1 time(s) → Neutral")
        elif count == 2:
            if i == mulank or i == bhagyank:
                analysis.append(f"Digit {i}: 2 time(s) → Positive (Mulank/Bhagyank)")
            else:
                analysis.append(f"Digit {i}: 2 time(s) → Strong Positive (Repeats Twice)")
        else:
            analysis.append(f"Digit {i}: {count} time(s) → Very Strong")
    return counts, analysis

def weak_and_missing_analysis(counts):
    analysis = []
    for i in range(1, 10):
        count = counts.get(i, 0)
        if count == 0:
            if i == 1:
                analysis.append("1: Missing → Lack of confidence, weak leadership, struggles with self-expression.")
            elif i == 2:
                analysis.append("2: Missing → Difficulty in cooperation, emotional imbalance.")
            elif i == 3:
                analysis.append("3: Missing → Lack of creativity, poor expression.")
            elif i == 4:
                analysis.append("4: Missing → Lack of discipline, instability, disorganization.")
            elif i == 5:
                analysis.append("5: Missing → Restlessness, communication issues, fear of change.")
            elif i == 6:
                analysis.append("6: Missing → Issues with responsibility, family imbalance, avoidance of duty.")
            elif i == 7:
                analysis.append("7: Missing → Disconnection from inner self, lack of faith, no depth.")
            elif i == 8:
                analysis.append("8: Missing → Lack of ambition or authority, difficulty managing money or goals.")
            elif i == 9:
                analysis.append("9: Missing → Lack of compassion, idealism, or empathy.")
    return analysis

def decision_making_style(digits):
    upper = [4, 9, 2]
    lower = [3, 5, 7]
    upper_count = sum(digits.count(i) for i in upper)
    lower_count = sum(digits.count(i) for i in lower)
    if upper_count > lower_count:
        return (upper_count, lower_count, "Calculative/logical decision making dominates.")
    elif lower_count > upper_count:
        return (upper_count, lower_count, "Intuitive/emotional decision making dominates.")
    else:
        return (upper_count, lower_count, "Balanced decision-making style.")

def get_numerology_report(name, day, month, year, current_year):
    report = {}

    mulank = calculate_mulank(day)
    bhagyank = calculate_bhagyank(day, month, year)
    name_number, raw_name_total = calculate_name_number(name)
    personal_year = calculate_personal_year(day, month, current_year)

    heart_desire_number = calculate_heart_desire_number(name)
    personality_number = calculate_personality_number(name)
    birthday_number = reduce_to_single_digit(day)
    maturity_number = reduce_to_single_digit(mulank + bhagyank)

    all_digits = [int(d) for d in f"{day:02d}{month:02d}{year}"]
    all_digits += [mulank, bhagyank]

    digit_counts, repeating_analysis = repeating_number_analysis(all_digits, mulank, bhagyank)

    report["name"] = name
    report["dob"] = f"{day:02d}-{month:02d}-{year}"
    report["mulank"] = (mulank, get_number_meaning(mulank))
    report["bhagyank"] = (bhagyank, get_number_meaning(bhagyank))
    report["name_number"] = (name_number, get_number_meaning(name_number))
    report["karmic_debt"] = raw_name_total if is_karmic_debt_number(raw_name_total) else None
    report["heart_desire"] = (heart_desire_number, get_number_meaning(heart_desire_number)) if heart_desire_number else None
    report["personality"] = (personality_number, get_number_meaning(personality_number)) if personality_number else None
    report["birthday_number"] = (birthday_number, get_number_meaning(birthday_number))
    report["maturity_number"] = (maturity_number, get_number_meaning(maturity_number))
    report["personal_year"] = (personal_year, get_number_meaning(personal_year))
    report["strong_planes"] = analyze_lo_shu_planes(all_digits)
    report["repeating_numbers"] = repeating_analysis
    report["missing_weak_numbers"] = weak_and_missing_analysis(digit_counts)
    report["decision_making"] = decision_making_style(all_digits)
    report["lo_shu_grid"] = digit_counts

    return report
