from logic import check_gym_days

def test_good_routine():
    # Hum dawa (assert) kar rahe hain ke agar 5 din likhein toh "Zabardast Routine!" aana chahiye
    assert check_gym_days(5) == "Zabardast Routine!"

def test_bad_routine():
    # Hum dawa kar rahe hain ke agar 2 din likhein toh "Thora aur zor lagao bhai." aana chahiye
    assert check_gym_days(2) == "Thora aur zor lagao bhai."