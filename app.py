from flask import Flask, render_template, request
from Main import *   # Import all functions from your Main.py numerology code

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        day = request.form.get("day", "")
        month = request.form.get("month", "")
        year = request.form.get("year", "")

        # Validate input
        if not name or not day.isdigit() or not month.isdigit() or not year.isdigit():
            error = "Please enter valid inputs for all fields."
            return render_template("index.html", error=error)

        day, month, year = int(day), int(month), int(year)

        # Call your numerology functions from Main.py
        mulank = calculate_mulank(day)
        bhagyank = calculate_bhagyank(day, month, year)
        name_number, raw_name_total = calculate_name_number(name)
        personal_year = calculate_personal_year(day, month, 2025)  # or current year dynamically

        heart_desire = calculate_heart_desire_number(name)
        personality = calculate_personality_number(name)
        birthday_number = reduce_to_single_digit(day)
        maturity_number = reduce_to_single_digit(mulank + bhagyank)

        all_digits = [int(d) for d in f"{day:02d}{month:02d}{year}"] + [mulank, bhagyank]
        strong_planes = analyze_lo_shu_planes(all_digits)
        digit_counts, repeating_analysis = repeating_number_analysis(all_digits, mulank, bhagyank)
        weak_missing = weak_and_missing_analysis(digit_counts)
        upper_count, lower_count, decision_note = decision_making_style(all_digits)

        # Pass all results to template
        return render_template(
            "index.html",
            result=True,
            name=name,
            mulank=mulank,
            mulank_meaning=get_number_meaning(mulank),
            bhagyank=bhagyank,
            bhagyank_meaning=get_number_meaning(bhagyank),
            name_number=name_number,
            name_number_meaning=get_number_meaning(name_number),
            karmic_debt=is_karmic_debt_number(raw_name_total),
            heart_desire=heart_desire,
            heart_desire_meaning=get_number_meaning(heart_desire) if heart_desire else None,
            personality=personality,
            personality_meaning=get_number_meaning(personality) if personality else None,
            birthday_number=birthday_number,
            birthday_number_meaning=get_number_meaning(birthday_number),
            maturity_number=maturity_number,
            maturity_number_meaning=get_number_meaning(maturity_number),
            personal_year=personal_year,
            personal_year_meaning=get_number_meaning(personal_year),
            strong_planes=strong_planes,
            repeating_analysis=repeating_analysis,
            weak_missing=weak_missing,
            decision_note=decision_note,
            upper_count=upper_count,
            lower_count=lower_count
        )

    # GET request
    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
