image bg hotel_ballroom = "images/backgrounds/luxuryHotelBallroom.jpeg"

label start:
    scene bg hotel_ballroom
    with fade

    "Tonight's invitation has brought you to a quiet hotel ballroom."
    "A grand staircase rises to the gallery, and the wide floor waits beneath the chandelier."
    "Where will you go first?"

    menu:
        "Take the staircase to the gallery":
            "From the upper landing, you can see the whole ballroom."
            "The evening is only just beginning."

        "Cross the ballroom floor":
            "Your footsteps echo across the empty room."
            "For a moment, the ballroom feels like it belongs to you."

    "You take a breath and decide to see what the night brings."
    return
