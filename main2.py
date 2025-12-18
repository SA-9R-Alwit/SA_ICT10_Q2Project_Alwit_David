from pyscript import display, document


def general_weighted_average(e):
    document.getElementById('student_info').innerHTML = ''
    document.getElementById('summary').innerHTML = ''
    document.getElementById('output').innerHTML = ''

    subjects = [
        'Science', 'Math', 'English', 'Filipino', 'ICT', 'PE',
        'SS', 'Music', 'CAT', 'TLE'
    ]

    # Unit weights (adjustable if needed)
    units = {
        'Science': 5,
        'Math': 5,
        'English': 5,
        'Filipino': 3,
        'ICT': 2,
        'PE': 1,
        'SS': 3,
        'Music': 1,
        'CAT': 1,
        'TLE': 2
    }

    first_name = document.getElementById('first_name').value
    last_name = document.getElementById('last_name').value

    grades = {
        'Science': float(document.getElementById('science').value),
        'Math': float(document.getElementById('math').value),
        'English': float(document.getElementById('english').value),
        'Filipino': float(document.getElementById('filipino').value),
        'ICT': float(document.getElementById('ict').value),
        'PE': float(document.getElementById('pe').value),
        'SS': float(document.getElementById('ss').value),
        'Music': float(document.getElementById('music').value),
        'CAT': float(document.getElementById('cat').value),
        'TLE': float(document.getElementById('tle').value)
    }

    weighted_sum = sum(grades[subj] * units[subj] for subj in subjects)
    total_units = sum(units[subj] for subj in subjects)
    gwa = weighted_sum / total_units

    summary = "\n".join([f"{subj}: {grades[subj]:.0f}" for subj in subjects])

    display(f"Name: {first_name} {last_name}", target="student_info")
    display(summary, target="summary")
    display(f"Your general weighted average is {gwa:.2f}", target="output")
