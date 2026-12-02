def show_profile(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)

show_profile(name="Deepi", city="Hyderabad", role="Trainer")
